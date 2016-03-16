One of the example implementation of the jTDC is designed for the VFB6 board from ELB using 3 DISCRIMINATER mezzanine cards. It's inputs and outputs are mapped as follows: 

<ul>
<li>MEZA: analog input channel 01-16</li>
<li>MEZB: analog input channel 17-32</li>
<li>MEZC: analog input channel 33-48</li>
<li>NIM[0]: Channel 0 input (trigger and busy) input (frontpanel, left NIM socket)</li>
<li>NIM[1]: Trigger A output (frontpanel, right NIM socket)</li>
<li>NIM[2]: Channel 49 input (backpanel, left NIM socket)</li>
<li>NIM[3]: Trigger B output (backpanel, right NIM socket)</li>
</ul>

The FPGA only sees the discriminated time-over-threshold signals and samples <i>BOTH</i> edges. The trailing edges of input channels 01-48 are stored as tdc channels 51-98.

<h2>VME config and readout register</h2>

All registers are 32bit registers and you must read/write all 32bits, even if you want to change/set/get only a specific bit. Some registers are so called toggle registers, they toggle back to 0x00000000 after one clock cycle and are used to trigger events (for example resets). The read value from such a toggle register has mostly a completely different source (for example status information) and has nothing to do with the toggle state of the register.


<h2>Config Register A @ 0xbase0020</h2>

<TABLE CELLPADDING=3 ALIGN="CENTER" >
<TR><TD ALIGN="RIGHT" width="150"><b>bits</b></TD><TD ALIGN="LEFT"><b>config value</b></TD></TR>
<TR><TD ALIGN="RIGHT">4-0</TD><TD ALIGN="LEFT">Set GeoID of the module. This ID is written into the header data of each event.</TD></TR>
<TR><TD ALIGN="RIGHT">5</TD><TD ALIGN="LEFT">Set to 1 to enable dutycycle count mode (check input state each clk cycle and count if state is high)</TD></TR>
<TR><TD ALIGN="RIGHT">6</TD><TD ALIGN="LEFT">Set to 1 to invert all inputs</TD></TR>
<TR><TD ALIGN="RIGHT">7</TD><TD ALIGN="LEFT">Set to 1 to use DISC_A_IN[0] instead of NIM[0] as trigger input</TD></TR>
<TR><TD ALIGN="RIGHT">15-8</TD><TD ALIGN="LEFT">Set maximum trigger window size to (N*5)<i> ns</i> (max 1250<i> ns</i>)</TD></TR>
</TABLE>

This is a configuration register, you can readback the current values at any given time. 


<h2>Config Register B @ 0xbase0028</h2>

<TABLE CELLPADDING=3 ALIGN="CENTER">
<TR><TD ALIGN="RIGHT" width="150"><b>bits</b></TD><TD ALIGN="LEFT"><b>config value</b></TD></TR>
<TR><TD ALIGN="RIGHT">8-0</TD><TD ALIGN="LEFT">busyshift (0-2500<i> ns</i> in steps of 5<i> ns</i>)</TD></TR>
<TR><TD ALIGN="RIGHT">9</TD><TD ALIGN="LEFT">enable lifetime gate for counters (stop counting on busy)</TD></TR>
<TR><TD ALIGN="RIGHT">15-11</TD><TD ALIGN="LEFT">busyextend (0-155<i> ns</i> in steps of 5<i> ns</i>, must not be larger than length of busy)</TD></TR>
<TR><TD ALIGN="RIGHT">19-16</TD><TD ALIGN="LEFT">high time (length) setting for trigger output: (5*N + 10)<i> ns</i></TD></TR>
<TR><TD ALIGN="RIGHT">23-20</TD><TD ALIGN="LEFT">dead time setting for trigger output: (5*N + 10)<i> ns</i></TD></TR>
<TR><TD ALIGN="RIGHT">26-24</TD><TD ALIGN="LEFT">3bit mask for trigger output NIM[1] to select OR of DISC_C, DISC_B and/or DISC_A (0x7 will put the logical OR of all DISC inputs on NIM[1], 0x2 just those of DISC_B)</TD></TR>
<TR><TD ALIGN="RIGHT">29-27</TD><TD ALIGN="LEFT">3bit mask for trigger output NIM[3] to select OR of DISC_C, DISC_B and/or DISC_A (0x7 will put the logical OR of all DISC inputs on NIM[3], 0x2 just those of DISC_B)</TD></TR>
<TR><TD ALIGN="RIGHT">30</TD><TD ALIGN="LEFT">disable external latch (scalers will not be latched by the trigger input)</TD></TR>
</TABLE>

This is a configuration register, you can readback the current values at any given time.


<h2>Trigger Register @ 0xbase0024</h2>

<TABLE CELLPADDING=3 ALIGN="CENTER">
<TR><TD ALIGN="RIGHT" width="150"><b>bit</b></TD><TD ALIGN="LEFT"><b>toggle actions</b></TD></TR>
<TR><TD ALIGN="RIGHT">0</TD><TD ALIGN="LEFT">TDC reset</TD></TR>
<TR><TD ALIGN="RIGHT">1</TD><TD ALIGN="LEFT">counter reset</TD></TR>
<TR><TD ALIGN="RIGHT">2</TD><TD ALIGN="LEFT">counter latch</TD></TR>
<TR><TD ALIGN="RIGHT">3</TD><TD ALIGN="LEFT">output reset (must be called after changing the high- or dead time settings, and after initial fw load)</TD></TR>
</TABLE>

This is a toggle register, the readback value of this register contains the following information:

<TABLE CELLPADDING=3 ALIGN="CENTER">
<TR><TD ALIGN="RIGHT" width="150"><b>bit</b></TD><TD ALIGN="LEFT"><b>value</b></TD></TR>
<TR><TD ALIGN="RIGHT">7-0</TD><TD ALIGN="LEFT">firmware version</TD></TR>
<TR><TD ALIGN="RIGHT">15-8</TD><TD ALIGN="LEFT">module id</TD></TR>
<TR><TD ALIGN="RIGHT">23-16</TD><TD ALIGN="LEFT">number of encoded bits per channel</TD></TR>
<TR><TD ALIGN="RIGHT">31-24</TD><TD ALIGN="LEFT">number of tdc channels </TD></TR>
</TABLE>


<h2>Enable Registers</h2>

<TABLE CELLPADDING=3 ALIGN="CENTER">
<TR><TD ALIGN="RIGHT" width="150"><b>address</b></TD><TD ALIGN="LEFT"><b>16bit bitmask to enable/disable channels (highest 16bit of 32bit registers are not used)</b></TD></TR>
<TR><TD ALIGN="RIGHT">0xbase2000</TD><TD ALIGN="LEFT">DISC input channels 16 - 01</TD></TR>
<TR><TD ALIGN="RIGHT">0xbase2004</TD><TD ALIGN="LEFT">DISC input channels 32 - 17</TD></TR>
<TR><TD ALIGN="RIGHT">0xbase2008</TD><TD ALIGN="LEFT">LVDS input channels 48 - 33</TD></TR>
</TABLE>

This is a configuration register, you can readback the current values at any given time.


<h2>Scaler Readout Registers</h2>

<b>CAUTION!</b> The scalers cannot be addressed directly! First read the clock counter and then read register 0x4000 98 times to get the 98 scaler values. For convenience, the addressbus is masked for register 0x4000, so one could also consecutively read address 0x4000 to 0x409B.

<TABLE CELLPADDING=3 ALIGN="CENTER">
<TR><TD ALIGN="LEFT" width="150"><b>address</b></TD><TD ALIGN="LEFT"><b>value in read-only register</b></TD></TR>
<TR><TD ALIGN="LEFT">0x0044</TD><TD ALIGN="LEFT">clock counter (a read request sets the current readout scaler to channel 0)</TD></TR>
<TR><TD ALIGN="LEFT">0x4000</TD><TD ALIGN="LEFT">scaler value of the current readout scaler (auto incrementation of the current readout scaler)</TD></TR>
</TABLE>