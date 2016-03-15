At current, there are only two example implementations for the VFB6 board from ELB with two different input cards configuration. The VFB6 board has the following I/O:
* 3 mezzanine input/output card connectors (A, B and C)
* 4 NIM connectors, each configurable as input or output

The first example implementation (a.k.a. LVDS version) is designed for using LVDS INPUT cards (32 LVDS inputs per mezzanine, thus 96 channel in total), the second implementation (a.k.a. DISC version) is designed for the DISCRIMINATOR INPUT cards (16 analog inputs per mezzanine, thus 48 channels in total). The discriminators operate independent from the FPGA, it only receives the discriminated time-over-treshold (ToT) signal. The DISC version is recording both edges of the discriminated signal, to be able to extract the ToT information from the data.

Besides the 96 LVDS / 48 analog input channels, two of the NIM inputs are recorded by the TDC, one of them can be used as trigger input.