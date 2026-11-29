# Inductor S-parameters with the IHP SG13G2 open PDK

Research environment and results for [one sentence on your research: SVD feature
extraction from inductor S-parameters, using open-source EM simulation].

## Environment
- IIC-OSIC-TOOLS (Docker) with the IHP SG13G2 Open PDK
- Windows 11, WSL2 (Ubuntu 22.04), Docker Desktop
- Start: `cd IIC-OSIC-TOOLS && ./start_vnc.sh`, then open http://localhost
- Extra package needed inside the container: `pip install gds2openEMS`
  (it may need to be reinstalled after the container is recreated)

## Contents
- `openems_workflow/` - copy of the PDK openEMS inductor workflow
  (`run_inductor_2port.py` and related files)
- `openems_workflow/results/` - plots (return loss, insertion loss, inductance, Q)
- `openems_workflow/output/run_inductor_2port_data/run_inductor_2port.s2p`
  - S-parameters of the 2 nH test inductor, 0-30 GHz, 401 points

## Results so far
- Full two-port openEMS simulation of the PDK inductor `L_2n0_twoport.gds` completed.
- Inductance about 2 nH near 10 GHz; self-resonance near 22.7 GHz.
- Run time: about 3 hours on a laptop (4 threads, 4.8 GB RAM limit).

## Next steps
- [your next steps]
