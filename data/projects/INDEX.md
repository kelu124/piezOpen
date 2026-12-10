# DIY projects index

| key | name / author | URL | what it builds | license | notes |
|---|---|---|---|---|---|
| openust | open-UST — Morgan Roberts (UCL BUG) | https://github.com/morganjroberts/open-UST | 256-el. 1.2 MHz ring array from 16-el. linear modules; docs, STL/STEP, PCBs, BOM | not stated in repo (see plan.md issue #8) | cloned shallow to data/projects/openust (ignored, 231 MB); guide: guides/roberts2023openust.md |
| echomods | echOmods — kelu124 | https://github.com/kelu124/echomods | open ultrasound modules (pulser, AFE, acquisition) | check LICENSE | owner's project; electronics, not transducers |
| un0rick | un0rick — kelu124 | https://github.com/kelu124/un0rick | single-channel iCE40/RPi ultrasound board | open hw/sw per README | owner's project; electronics |
| lit3rick | lit3rick — kelu124 | https://github.com/kelu124/lit3rick | up5k pulse-echo board | not stated | owner's project; electronics |
| murgen | Murgen — kelu124 | https://hackaday.io/project/9281-murgen-open-source-ultrasound-imaging | single-element imaging kit < $500 | not checked | uses commercial transducer via SMA |
| qmz432 | Ultrasound-imaging-device — QMZ432 | https://github.com/Qmz432/Ultrasound-imaging-device | planned self-made phased array + HV7361/AD8331 board | TAPR OHL / GPLv3 / CC BY-SA 3.0 | array part stalled 2023 (datasheets + 1 MATLAB script) |
| dhvani | Dhvani — H. Sabbella | https://github.com/HemanthSabbella/Dhvani | 8-ch transceiver muxed to 128-el. probe | not stated | electronics, commercial probe |
| diyechosounder | DIY echosounder — Cees Meijer | https://hackaday.io/project/174731-diy-echosounder | PZT-5 disc 40×4 mm (512 kHz) in PVC tube, 3D-printed honeycomb air backing, epoxy/PUR potting | not stated | real transducer build, sub-MHz |
| openecho | Open Echo — Neumi | https://github.com/Neumi/open_echo | Arduino echosounder (TUSS4470) | none detected | ~200 kHz commercial transducer |
| openlifu | Open-LIFU — Openwater | https://github.com/OpenwaterHealth | FUS system with 64-el. 2D arrays | CERN-OHL-S-2.0 / Apache-2.0 | array fabrication not documented |
| fusfscanner | FUS Foundation hydrophone scanner | https://github.com/SamC873/FUSF_Hydrophone_Scanner | low-cost hydrophone scanning rig | not stated | for characterisation |
| hmcphased | Harvey Mudd low-cost underwater phased array (IUS 2021) | https://uro.hmc.edu/sites/default/files/publications/2022-10/IUS2021_Ultrasound_Imager_4page.pdf | 3×3 array of APC 42-1012 cylinders (92 kHz), dip-coated matching, $1710 | "open source", no repo | out of band |
| ultraino | Ultraino — A. Marzo | https://github.com/asiermarzo/Ultraino | airborne 40 kHz phased array | MIT | out of band, reference only |
| ultrasonicholo | ultrasonic-holography | https://github.com/ultrasonic-homies/ultrasonic-holography | airborne phased array | MIT | out of band |
| gladys | Gladys hydrophone — J. Ryckebusch | https://www.instructables.com/The-Gladys-Hydrophone | piezo-cylinder hydrophone kit | not checked | audio band |
| ccrma | Build Your Own Hydrophone — Stanford CCRMA | https://ccrma.stanford.edu/courses/220a/static/BuildYourOwnHydrophone.pdf | piezo disc hydrophone | not checked | audio band |
| xmasonv2 | xMasonV2 — ModularUS | https://github.com/ModularUS/xMasonV2 | Python transfer-matrix (Mason) sim of multi-layer piezo stacks: electrical impedance, S11, Smith chart; YAML stacks + material DB | Apache-2.0 | **design tool candidate**; material DB lacks PZT-5A/W-epoxy (add YAMLs) |
| thurner-uts | Ultrasound_Transducer_Simulator — S. Thurner (TU Graz) | https://github.com/stephanthurner/Ultrasound_Transducer_Simulator | MATLAB Mason model + L-C matching network synthesis to 50 Ω, from model or VNA CSV | MIT | electrical matching to pulser/AFE |
| transducer-design-web | transducer-design — dvsnehal | https://github.com/dvsnehal/transducer-design | in-browser KLM simulation + NSGA-II optimisation (Pyodide) | not stated | simulation only, not validated vs lab (per README) |
| esdiva | eSDIva — E. Rivera | https://github.com/EstebanRivera08/eSDIva | acoustic field simulator (spatial impulse response) | BSD-3-Clause | beam/field prediction |
| ultrasoundmodels | UltrasoundModels — tomriis | https://github.com/tomriis/UltrasoundModels | array field simulation | BSD-3-Clause | beam/field prediction |
| transmission-analyzer | UltrasoundTransmissionAnalyzer — nnunofernandes | https://github.com/nnunofernandes/UltrasoundTransmissionAnalyzer | MATLAB through-transmission analysis (c, attenuation of samples) | Apache-2.0 | measure c/Z/α of home-made matching/backing samples |
| mouse-cap | MOUSE-CAP — Samuel-MIT | https://github.com/Samuel-MIT/transducer-holder-for-focused-ultrasound-MOUSE-CAP | customisable 3D-printed transducer holder (Onshape) | MIT | mechanics only |
| pic0rick | pic0rick — kelu124 | https://github.com/kelu124/pic0rick | rp2040 pulse-echo acquisition board | NOASSERTION | owner's project; electronics |
| minus | minus — kelu124 | https://github.com/kelu124/minus | PIC32AK + rp2350 ultrasound platform | NOASSERTION | owner's project; electronics |
| wulpus | wulpus-pro-max — Sergio5714 | https://github.com/Sergio5714/wulpus-pro-max | wearable low-power ultrasound platform | not stated | electronics |
| awesome-openwater | awesome-openwater — OpenwaterHealth | https://github.com/OpenwaterHealth/awesome-openwater | curated list (Open-LIFU ecosystem) | CC0-1.0 | no transducer fabrication content found |
| hu-stereotactic | stereotactic-system — ChenUltrasoundLabWUSTL | https://github.com/ChenUltrasoundLabWUSTL/stereotactic-system | design files for the $80 3D-printed focused transducer + stereotactic frame (hu2022affordable / hu2023protocol) | not checked | single-element focused build — CAD for housing |
