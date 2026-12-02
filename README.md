# Inductor S-parameters with the IHP SG13G2 open PDK

Research environment and results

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

## Running on a remote server (tested on an Oracle Cloud free VM)

1. Connect: `ssh -i <key> ubuntu@<server-ip>`
2. Install Docker, then start the tools:
   `git clone --depth=1 https://github.com/iic-jku/IIC-OSIC-TOOLS.git`
   `cd IIC-OSIC-TOOLS && ./start_vnc.sh`
3. From your laptop, open a tunnel: `ssh -i <key> -L 8080:localhost:80 ubuntu@<server-ip>`
   then open http://localhost:8080/?password=abc123
4. Inside the container: `pip install gds2openEMS`

Do not open ports 80 or 5901 to the internet (the desktop password is the default).

## Notes

* `refined_cellsize = 1.0`: the two-port run takes about 3 hours on a laptop (4 threads) and matches the PDK reference (about 2 nH at 10 GHz, resonance near 22.7 GHz).
* `refined_cellsize = 4.0`: about 9 minutes per excitation on a 1 GB server, but the result is wrong (0.05 nH). The mesh is too coarse for this geometry.
* TODO: find the coarsest valid mesh, and use 1 to 20 GHz with 191 points to match the EMX data.
