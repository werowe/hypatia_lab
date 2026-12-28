"""Compile the actual chip C files against a host GPIO mock and test all states."""
from collections import Counter
import csv
import ctypes
import itertools
import json
import subprocess
import tempfile
from pathlib import Path
from generate_diagram import ROOT, CHIPS, QUAD, INV, build

def compile_models(folder):
    objects=[]
    for part in CHIPS:
        stem=part.lower()
        output=folder/f"{stem}.o"
        subprocess.run(["cc","-Wall","-Wextra","-Werror","-fPIC","-c","-I",str(ROOT/"tests"),
                        "-Dchip_init=init_"+stem,str(ROOT/f"{stem}.chip.c"),"-o",str(output)],check=True)
        objects.append(str(output))
    library=folder/"alu.so"
    subprocess.run(["cc","-shared","-fPIC","-I",str(ROOT/"tests"),*objects,
                    str(ROOT/"tests/mock_gpio.c"),"-o",str(library)],check=True)
    lib=ctypes.CDLL(str(library))
    for fn,args in ((lib.drive_net,2),(lib.bind_pin,2),(lib.read_net,1)):
        fn.argtypes=[ctypes.c_uint32]*args
        fn.restype=ctypes.c_uint32 if args==1 else None
    return lib

def expected(a,b,q):
    a0,a1,b0,b1,q0,q1=a%2,a//2,b%2,b//2,q%2,q//2
    s0,c1=(a0+b0)%2,(a0+b0)//2
    p1,g1=(a1+b1)%2,(a1+b1)//2
    s1=(a1+b1+c1)%2
    r0,r1=max(a0,b0),max(a1,b1)
    result=((a+b)%4,a^b,a&b,a|b)[q]
    checks=dict(s0=s0,C1=c1,P1=p1,G1=g1,s1=s1,T1=int(a1!=b1 and c1==1),
                c2=int(a+b>=4),R0=r0,R1=r1,q0n=1-q0,q1n=1-q1,Y1=result//2,Y0=result%2)
    for i,(l,h) in enumerate(zip((s0,s0,c1,r0),(s1,p1,g1,r1))):
        checks[f"D{i}"]=int(i==q)
        checks[f"L{i}"]=l if i==q else 0
        checks[f"H{i}"]=h if i==q else 0
    for channel in "LH":
        checks[f"{channel}01"]=max(checks[f"{channel}0"],checks[f"{channel}1"])
        checks[f"{channel}23"]=max(checks[f"{channel}2"],checks[f"{channel}3"])
    return checks

def main():
    spec=json.loads((ROOT/"netlist.json").read_text())
    diagram,_=build(spec)
    assert Counter(g["op"] for g in spec["gates"]) == Counter(AND=15,OR=9,XOR=3,NOT=2)
    assert list(spec["chips"]) == [f"U{i}" for i in range(1,10)]
    assert [(p["board"],p["column"]) for p in spec["chips"].values()] == [
        ("A",5),("A",23),("A",41),("B",3),("B",13),("B",23),("B",33),("B",43),("B",53)]
    assert Counter(p["type"] for p in diagram["parts"] if not p["type"].startswith("chip-")) == Counter({
        "wokwi-breadboard":2,"wokwi-slide-switch":6,"wokwi-led":3,"wokwi-resistor":3,
        "wokwi-vcc":1,"wokwi-gnd":1,"wokwi-text":21})
    assert diagram==json.loads((ROOT/"diagram.json").read_text())
    with tempfile.TemporaryDirectory() as temp:
        lib=compile_models(Path(temp))
        # Test every channel, including those unused in the production wiring.
        for j,(part,operator) in enumerate(CHIPS.items()):
            offset=80+j*16
            for pin in range(1,15):
                lib.bind_pin(pin,offset+pin)
            lib.drive_net(offset+14,1)
            getattr(lib,"init_"+part.lower())()
            groups = [(a,0,out) for a,out in INV] if operator=="!" else QUAD
            for a,b,out in groups:
                for x,y in itertools.product(range(2),repeat=2):
                    lib.drive_net(offset+a,x)
                    if b:
                        lib.drive_net(offset+b,y)
                    target={"!":1-x,"^":x^y,"&":x&y,"|":x|y}[operator]
                    assert lib.read_net(offset+out)==target,(part,a,b,out,x,y)
            lib.drive_net(offset+14,0)
            assert all(lib.read_net(offset+out)==0 for _,_,out in groups)
        signals=["GND","VCC",*spec["defaults"],*(g["output"] for g in spec["gates"])]
        nets={name:i for i,name in enumerate(signals)}
        lib.drive_net(nets["VCC"],1)
        for j,(chip,pins) in enumerate(spec["chips"].items()):
            for pin,item in pins["pins"].items():
                net=item["net"]
                lib.bind_pin(int(pin),nets[net] if net is not None else 200+j*15+int(pin))
            getattr(lib,"init_"+pins["part"].lower())()
        with (ROOT/"test_vectors.csv").open("w",newline="") as file:
            table=csv.writer(file, lineterminator="\n")
            fields=list(expected(0,0,0))
            table.writerow(["A","B","Q",*("expected_"+f for f in fields),*("host_gpio_"+f for f in fields)])
            for a,b,q in itertools.product(range(4),repeat=3):
                for name,value in (("A",a),("B",b),("Q",q)):
                    for bit in (0,1):
                        lib.drive_net(nets[f"{name}{bit}"],(value>>bit)&1)
                e=expected(a,b,q)
                observed={f:lib.read_net(nets[f]) for f in fields}
                assert observed==e,(a,b,q,e,observed)
                table.writerow([f"{a:02b}",f"{b:02b}",f"{q:02b}",*e.values(),*observed.values()])
    print("Physical graph verified; 18 chip channels and all 64 ALU states passed in host GPIO tests.")

if __name__=="__main__":
    main()
