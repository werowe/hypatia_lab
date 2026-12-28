"""Generate Wokwi project and editing tables from the physical assembly netlist."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAILS = {"t+":"tp","t-":"tn","b+":"bp","b-":"bn"}
CHIPS = {"74HC86":"^","74HC08":"&","74HC32":"|","74HC04":"!"}
QUAD = ((1,2,3),(4,5,6),(9,10,8),(12,13,11))
INV = ((1,2),(3,4),(5,6),(9,8),(11,10),(13,12))
PITCH = 9.6


def socket(position):
    board, hole = position.split(":")
    if board == "Supply":
        return "power:VCC" if hole == "+" else "ground:GND"
    if hole[:2] in RAILS:
        # The lesson uses 63 coordinate columns. Wokwi has 50 rail holes;
        # reserve 25 left / 25 right, preserving distinct used holes.
        col=int(hole[2:])
        index = col if col<=31 else 26+col-32
        assert (1<=index<=25 if col<=31 else 26<=index<=50), position
        return f"{board}:{RAILS[hole[:2]]}.{index}"
    row, col = re.fullmatch(r"([a-j])(\d+)",hole).groups()
    assert 1 <= int(col) <= 63
    return f"{board}:{col}{'t' if row in 'abcde' else 'b'}.{row}"


def chip_pin(number):
    return {"7":"GND","14":"VCC"}.get(str(number), f"P{number}")


def build(spec):
    parts, connections, rows = [],[],[]
    allowed={}
    def part(kind,id,x,y,pins=(),attrs=None,rotate=None):
        assert id not in allowed
        allowed[id]=set(pins)
        item=dict(type=kind,id=id,top=round(y,2),left=round(x,2),attrs=attrs or {})
        if rotate is not None:
            item["rotate"]=rotate
        parts.append(item)

    def label(id,text,x,y):
        part("wokwi-text",id,x,y,attrs={"text":text})

    def add(id,a,b,net,color,phase,route=None,reference_a="",reference_b=""):
        for endpoint in (a,b):
            component,pin=endpoint.split(":")
            assert pin in allowed[component], (id,endpoint)
        points = route if route is not None else ["v0"]
        connections.append([a,b,color,points])
        rows.append((id,phase,net,color,reference_a,a,reference_b,b," ".join(points)))

    terminal_pins=[f"{col}{side}.{row}" for col in range(1,64)
                   for side,letters in (("t","abcde"),("b","fghij")) for row in letters]
    rail_pins=[f"{rail}.{i}" for rail in RAILS.values() for i in range(1,51)]
    for board, p in spec["web_layout"]["boards"].items():
        part("wokwi-breadboard",board,p["left"],p["top"],terminal_pins+rail_pins)
        label(f"label_{board}",f"Board {board} — {'calculation' if board=='A' else 'selection'}",0,p["top"]-49)
    label("legend","Red +5 V   Black GND   Orange data   Purple c2\nBlue Q / inverted Q   Green D0–D3",304,-88)
    part("wokwi-vcc","power",-68,16,["VCC"])
    part("wokwi-gnd","ground",-68,57,["GND"])
    for chip,p in spec["chips"].items():
        board_y=spec["web_layout"]["boards"][p["board"]]["top"]
        x = (p["column"]-1)*PITCH + 12
        part("chip-"+p["part"].lower(),chip,x,board_y+64,
             [chip_pin(i) for i in range(1,15)],rotate=270)
        label("label_"+chip,f"{chip}  {p['part']}",x,board_y+29)
        for i,pin in p["pins"].items():
            if pin["net"] is not None:
                add(f"{chip}_P{i}",f"{chip}:{chip_pin(i)}",socket(pin["socket"]),
                    pin["net"],color_for(pin["net"]),2,["v0"],f"{chip} pin {i}",pin["socket"])
    for c in spec["components"]:
        kind, name = c["kind"],c["name"]
        if kind=="capacitor":
            continue
        a=c["ports"][0]
        board,hole=a.split(":")
        column=int(hole[1:])
        x = (column-1)*PITCH+15
        top=spec["web_layout"]["boards"][board]["top"]
        if kind=="switch":
            y=top+(-19 if board=="A" else 190)
            part("wokwi-slide-switch",name,x,y,["1","2","3"],
                 {"bounce":"0","value":"" if spec["defaults"][name] else "1"})
            label("label_"+name,name,x,y-17 if board=="A" else y+20)
            for i,(net,port) in enumerate(zip(("VCC",name,"GND"),c["ports"]),1):
                add(f"{name}_P{i}",f"{name}:{i}",socket(port),net,color_for(net),c["scene"],["v0"],
                    f"{name} terminal {i}",port)
        elif kind=="led":
            y=top-53 if name!="c2" else top+164
            part("wokwi-led",name,x,y,["A","C"],{"color":"yellow" if name=="c2" else "green"})
            label("label_"+name,name,x+13,y-12)
            for pin,port in zip(("A","C"),c["ports"]):
                net=f"{name}_anode" if pin=="A" else "GND"
                add(f"{name}_{pin}",f"{name}:{pin}",socket(port),net,color_for(net),10,["v0"],
                    f"{name} {pin}",port)
        elif kind=="resistor":
            name=name.split()[0]
            y=top-23 if name!="c2" else top+134
            part("wokwi-resistor",f"R_{name}",x-18,y,["1","2"],{"value":"1000"})
            for pin,port in zip(("1","2"),c["ports"]):
                net=name if pin=="1" else f"{name}_anode"
                add(f"R_{name}_{pin}",f"R_{name}:{pin}",socket(port),net,color_for(net),10,["v0"],
                    f"{name} 1 kΩ pin {pin}",port)

    for w in spec["wires"]:
        a,b = list(map(socket,(w["start"],w["end"])))
        route = ["v0"]
        if w["scene"]==8 and w["start"].startswith("A:"):
            # Route across the gutter at eight distinct levels before entering B.
            i = [s[0] for s in spec["exact_interboard"]].index(w["net"])
            source_col=int(re.search(r"\d+",w["start"])[0])
            dest_col=int(re.search(r"\d+",w["end"])[0])
            source_row = "abcdefghij".index(w["start"].split(":")[1][0])
            vertical = 181 + 9.6*i - (47 + 9.6*source_row + (19.2 if source_row>=5 else 0))
            route=[f"v{vertical:.1f}",f"h{(dest_col-source_col)*PITCH:.1f}"]
        add(w["id"],a,b,w["net"],w["color"],w["scene"],route,w["from_ref"],w["to_ref"])
    assert len({r[0] for r in rows})==len(rows)
    validate(spec,connections)
    return dict(version=1,author="Hypatia Academy",editor="wokwi",parts=parts,
                connections=connections,dependencies={}),rows


def color_for(net):
    if net in ("VCC","GND"):
        return "red" if net=="VCC" else "black"
    if net in ("Q0","Q1","q0n","q1n"):
        return "blue"
    if re.fullmatch(r"D[0-3]",net):
        return "green"
    return "purple" if net.startswith("c2") else "orange"


def validate(spec,connections):
    # Model two rail halves and each individual upper/lower terminal strip.
    def key(port):
        part,pin=port.split(":")
        if part not in ("A","B"):
            return port
        group, row = pin.split(".")
        return (part,group,int(row)>25) if group in RAILS.values() else (part,group)
    parent={}
    def root(port):
        key_ = key(port)
        while key_ in parent:
            key_ = parent[key_]
        return key_
    for a,b,*_ in connections:
        x,y = root(a),root(b)
        if x!=y:
            parent[x]=y
    occupied=Counter(end for wire in connections for end in wire[:2] if end.split(":")[0] in ("A","B"))
    assert max(occupied.values())==1, [p for p,n in occupied.items() if n>1]
    expected={"VCC":root("power:VCC"),"GND":root("ground:GND")}
    for name in spec["defaults"]:
        expected[name]=root(f"{name}:2")
        assert root(f"{name}:1")==expected["VCC"] and root(f"{name}:3")==expected["GND"]
    for g in spec["gates"]:
        ic,p=g["pin"].split("-")
        expected[g["output"]]=root(f"{ic}:{chip_pin(p)}")
    assert len(set(expected.values()))==len(expected)
    for chip,p in spec["chips"].items():
        for number,entry in p["pins"].items():
            anchor=f"{chip}:{chip_pin(number)}"
            if entry["net"] is not None:
                assert root(anchor)==expected[entry["net"]], anchor
            else:
                assert root(anchor)==anchor and entry["direction"]=="out", anchor
    for name in ("Y0","Y1","c2"):
        assert root(f"R_{name}:1")==expected[name]
        assert root(f"R_{name}:2")==root(f"{name}:A") not in expected.values()
        assert root(f"{name}:C")==expected["GND"]


def main():
    spec=json.loads((ROOT/"netlist.json").read_text())
    diagram,rows=build(spec)
    (ROOT/"diagram.json").write_text(json.dumps(diagram,indent=2)+"\n")
    with (ROOT/"wiring.csv").open("w",newline="") as file:
        csv.writer(file, lineterminator="\n").writerows([("id","scene","net","color","from_ref","from_pin","to_ref","to_pin","route"),*rows])
    assembly=[]
    for phase in range(1,11):
        entries=[r[0] for r in rows if r[1]==phase]
        assembly.append({"scene":phase,"boards":["A","B"] if phase==1 else [],
                         "place":list(spec["chips"]) if phase==2 else [],"connections":entries,
                         "physical_decouplers":[c for c in spec["components"] if c["kind"]=="capacitor"] if phase==3 else []})
    (ROOT/"assembly_steps.json").write_text(json.dumps(assembly,indent=2)+"\n")
    print(f"{len(diagram['parts'])} parts, {len(rows)} connections, connectivity verified")


if __name__=="__main__":
    main()
