# The jTDC v6

The jTDC is an FPGA based high resolution TDC implemented on Xilinx Spartan 6 and compatible FPGAs. It is used at the [BGO-OD experiment](https://bgo-od.physik.uni-bonn.de/) located at the [ELSA facility](http://www-elsa.physik.uni-bonn.de/index_en.html) in Bonn/Germany. The first prototype was developed on a Xilinx Virtex 5 FPGA for the COMPASS experiment located at CERN.

As a proof of concept, this repository not only contains the sources for the core modules of the jTDC, but also two complete example implementations for the [VFB6 FPGA board](http://www.elbonn.de/cms/downloader.php?filename=ELB-VME-VFB6-Product-Description.pdf) manufactured by [ELB](http://www.elbonn.de/cms/item.php?theme=contact&language=en). I will include any other working implementation for other FPGA boards, if provided.

# Features of example implementations: 

* 96 LVDS input channels or 48 DISC input channels and 2 NIM input channels with 40ps average bin size (30ps RMS) 
* All inputs can be inverted. 
* Scalers (32bit @200MHz) for every input channel, which can also operate in duty cycle mode. 
* Scalers support a lifetime-count-mode, if DAQ provides a busy signal

* Trigger input: Either NIM[0] or LVDS_A_IN[0] / DISC_A_IN[0]
* Maximum input rate without missing hits: 200MHz (valid for all inputs at the same time) 
* Minimum length of input signals: 3ns
* Double pulse resolution: 5ns
* Max hits per event stored in DATA-FIFO: 15.360, limiting the trigger window to 775ns at full rate on all channels (at lower rate limited by BRAM size to 1250ns). 
* Readout during lifetime. 
* Trigger outputs (logical OR of all input signals or subsets) available on NIM[1] and NIM[3] 
