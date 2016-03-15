One of the example implementation of the jTDC is designed for the VFB6 board from ELB using 3 LVDS input mezzanine cards. It's inputs and outputs are mapped as follows: 

* MEZA: LVDS input channel 01-32
* MEZB: LVDS input channel 33-64
* MEZC: LVDS input channel 65-96
* NIM[0]: Channel 0 input (trigger and busy) input (frontpanel, left NIM socket) 
* NIM[1]: Trigger A output (frontpanel, right NIM socket) 
* NIM[2]: Channel 97 input (backpanel, left NIM socket) 
* NIM[3]: Trigger B output (backpanel, right NIM socket) 

## VME config- and readout-register

All registers are 32bit registers and you must read/write all 32bits, even if you want to change/set/get only a specific bit. Some registers are so called toggle registers, they toggle back to 0x00000000 after one clock cycle and are used to trigger events (for example resets). The read value from such a toggle register has mostly a completely different source (for example status information) and has nothing to do with the toggle state of the register.

### VME Config-Register A @ 0xBASE0020
<TABLE CELLPADDING=3 ALIGN="CENTER" >
<TR><TD ALIGN="RIGHT" width="100"><b>bits</b></TD><TD ALIGN="LEFT"><b>config value</b></TD></TR>
<TR><TD ALIGN="RIGHT">4-0</TD><TD ALIGN="LEFT">Set GeoID of the module. This ID is written into the header data of each event.</TD></TR>
<TR><TD ALIGN="RIGHT">5</TD><TD ALIGN="LEFT">Set to 1 to enable dutycycle count mode (check input state each clk cycle and count if state is high)</TD></TR>
<TR><TD ALIGN="RIGHT">6</TD><TD ALIGN="LEFT">Set to 1 to invert all inputs</TD></TR>
<TR><TD ALIGN="RIGHT">7</TD><TD ALIGN="LEFT">Set to 1 to use LVDS_A_IN[0] instead of NIM[0] as trigger input</TD></TR>
<TR><TD ALIGN="RIGHT">15-8</TD><TD ALIGN="LEFT">Set maximum trigger window size to (N*5)<i> ns</i> (max 1250<i> ns</i>)</TD></TR>
</TABLE>

This is a configuration register, you can readback the current values at any given time. 


### VME Config Register B @ 0xBASE0028

<TABLE CELLPADDING=3 ALIGN="CENTER">
<TR><TD ALIGN="RIGHT" width="100"><b>bits</b></TD><TD ALIGN="LEFT"><b>config value</b></TD></TR>
<TR><TD ALIGN="RIGHT">8-0</TD><TD ALIGN="LEFT">busyshift (0-2500<i> ns</i> in steps of 5<i> ns</i>)</TD></TR>
<TR><TD ALIGN="RIGHT">9</TD><TD ALIGN="LEFT">enable lifetime gate for counters (stop counting on busy)</TD></TR>
<TR><TD ALIGN="RIGHT">15-11</TD><TD ALIGN="LEFT">busyextend (0-155<i> ns</i> in steps of 5<i> ns</i>, must not be larger than length of busy)</TD></TR>
<TR><TD ALIGN="RIGHT">19-16</TD><TD ALIGN="LEFT">high time (length) setting for trigger output: (5*N + 10)<i> ns</i></TD></TR>
<TR><TD ALIGN="RIGHT">23-20</TD><TD ALIGN="LEFT">dead time setting for trigger output: (5*N + 10)<i> ns</i></TD></TR>
<TR><TD ALIGN="RIGHT">26-24</TD><TD ALIGN="LEFT">3bit mask for trigger output NIM[1] to select OR of LVDS_C, LVDS_B and/or LVDS_A (0x7 will put the logical OR of all LVDS inputs on NIM[1], 0x2 just those of LVDS_B)</TD></TR>
<TR><TD ALIGN="RIGHT">29-27</TD><TD ALIGN="LEFT">3bit mask for trigger output NIM[3] to select OR of LVDS_C, LVDS_B and/or LVDS_A (0x7 will put the logical OR of all LVDS inputs on NIM[3], 0x2 just those of LVDS_B)</TD></TR>
<TR><TD ALIGN="RIGHT">30</TD><TD ALIGN="LEFT">disable external latch (scalers will not be latched by the trigger input)</TD></TR>
</TABLE>


### VME Trigger-Register @ 0xBASE0024

<TABLE CELLPADDING=3 ALIGN="CENTER">
<TR><TD ALIGN="RIGHT" width="100"><b>bit</b></TD><TD ALIGN="LEFT"><b>toggle actions</b></TD></TR>
<TR><TD ALIGN="RIGHT">0</TD><TD ALIGN="LEFT">TDC reset</TD></TR>
<TR><TD ALIGN="RIGHT">1</TD><TD ALIGN="LEFT">counter reset</TD></TR>
<TR><TD ALIGN="RIGHT">2</TD><TD ALIGN="LEFT">counter latch</TD></TR>
<TR><TD ALIGN="RIGHT">3</TD><TD ALIGN="LEFT">output reset (must be called after changing the high- or dead time settings, and after initial fw load)</TD></TR>
</TABLE>

This is a toggle register, the readback value of this register contains the following information:

<TABLE CELLPADDING=3 ALIGN="CENTER">
<TR><TD ALIGN="RIGHT" width="100"><b>bit</b></TD><TD ALIGN="LEFT"><b>value</b></TD></TR>
<TR><TD ALIGN="RIGHT">7-0</TD><TD ALIGN="LEFT">firmware version</TD></TR>
<TR><TD ALIGN="RIGHT">15-8</TD><TD ALIGN="LEFT">module id</TD></TR>
<TR><TD ALIGN="RIGHT">23-16</TD><TD ALIGN="LEFT">number of encoded bits per channel</TD></TR>
<TR><TD ALIGN="RIGHT">31-24</TD><TD ALIGN="LEFT">number of tdc channels </TD></TR>
</TABLE>
