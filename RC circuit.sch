v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
F {}
E {}
N 0 -90 0 -60 {lab=#net1}
N 0 -90 80 -90 {lab=#net1}
N 140 -90 230 -90 {lab=#net2}
N 230 -90 230 -70 {lab=#net2}
N 230 -10 230 0 {lab=0}
C {res.sym} 110 -90 1 0 {name=R1
value=1k
footprint=1206
device=resistor
m=1}
C {capa.sym} 230 -40 0 0 {name=C1
m=1
value=1p
footprint=1206
device="ceramic capacitor"}
C {vsource.sym} 0 -30 0 0 {name=V1 value="PULSE(0 1 0.5n 100p 100p 1n 2n") savecurrent=false}
C {gnd.sym} 230 0 0 0 {name=l1 lab=0}
C {gnd.sym} 230 0 0 0 {name=l2 lab=0}
C {gnd.sym} 230 0 0 0 {name=l3 lab=0}
C {gnd.sym} 0 0 0 0 {name=l4 lab=0}
C {code.sym} -140 -130 0 0 {name=s1 only_toplevel=false 
value= "
.tran 100p 10n
.save all
"}
