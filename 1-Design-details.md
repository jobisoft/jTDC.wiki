<!-- WIKIDOC PDFONLY
<h1>###_WIKIDOC_TITLE_###</h1>
WIKIDOC PDFONLY -->

<p>This section provides details about the most important elements and concepts of the jTDC.</p>

<h2>1.1 BRAM recorder</h2>

<img align="right" class="nr001" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_implementation/BRAM_recorder.png">

The central element of the jTDC is the BRAM recorder. Since most FPGAs feature lots of on-chip-memory (BRAM), the input status of each data channel (hit or no hit) is directly stored in the BRAM without doing any buffering, filtering or sorting. 

On Xilinx Spartan6 FPGAs, a single BRAM can be configured as 32x512, which provides storage for 512 32bit words (9 bit address space). Consider the following setup: 

<ul>
<li>BRAM is driven by a 200<i>MHz</i> clock and is always in write mode.</li>
<li>9bit-BRAM-address is incremented on each clock cycle (looping after 512 cycles).</li>
<li>Input status of 32 data channels are used as BRAM inputs.</li>
</ul>

This setup allows to reconstruct the input status of all 32 channels for the last 2500<i>ns</i> (after the BRAM looped once). Since the input status of each channel is refreshed every 5<i>ns</i>, the BRAM recorder has a double pulse resolution of 5<i>ns</i> (if two hits are within 5<i>ns</i>, only one of them will be recorded).

<h2>1.2 Trigger channel</h2>

<p>A dedicated trigger channel is used to stop the recording.</p>

<p align="center">
<img class="nr002" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_implementation/simple_tdc.png">
</p>

<p>A busy flag indicates, whether the tdc is recording or waiting for read-out. The read-out is controlled by sending "readnext" commands via VME, to decrement the 9bit-BRAM-address. The currently addressed memory cell can be read via VME. After all data has been read by rewinding the BRAM, a "restart" command is issued and the tdc switches back to recording mode.</p>

<p>During read-out, this kind of tdc is not recording any data and is ignoring trigger inputs.</p>

<h2>1.3 Double page memory</h2>

<p>The tdc should continue to record data during read-out. This is achieved by using two independent memory areas. On a trigger input, the recording is not stopped but simply continued in a second memory page by flipping the page bit: The page bit is used as the 9th bit of the BRAM-read-address and the inverted page bit is used as the 9th bit of the BRAM-write-address.</p>

<p align="center">
<img class="nr003" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_implementation/doublepage_TDC.png">
</p>

<p>By flipping the page bit, the former write-to-page becomes the read-from-page. To prevent further page flipping until the read-from-page has been read-out completely, the page bit is locked until a "restart" command is send. So trigger inputs during read-out will be ignored.</p>

<h2>1.4 High resolution sampling & encoding</h2>

<p>To obtain a resolution higher than the 5<i>ns</i> from sampling with the system clock, the jTDC implements the tapped-delay-line method using carry chains.</p>

<p align="center">
<img class="nr004" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_implementation/TDL.png">
</p>

<p>To reduce the length of the carry chain, it is driven by 400<i>MHz</i> instead of 200<i>MHz</i> and its 84 steps cover a bit more than 2.5<i>ns</i>. The 84 bits wide high resolution pattern received from the carry chain sampler is encoded into 7 bits, representing the position of the leading edge of the signal inside the chain, the desired high resolution time information. This implies, that only one leading edge within 2.5<i>ns</i> can be recorded (the first one).</p>

<p>The 7bit information from the encoder is transferred to the 200<i>MHz</i> clock domain and the relation to the 400<i>MHz</i> clock is stored in an additional 8th bit. If there are two hits within one 200<i>MHz</i> clock cycle, only the first one survives, so the double pulse resolution is 5<i>ns</i>.</p>

<p align="center">
<img class="nr005" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_implementation/high_resolution_TDC.png">
</p>

<p>So besides the single hit bit (hit or no hit) for each input channel, the jTDC also stores the high resolution time information (8 bit) for each channel into the BRAM. So the jTDC needs lots of BRAM, but there usually is plenty (17% used BRAM on Xilinx XC6SLX150).</p>

<h2>1.5 Serializer</h2>

<p>The serializer automates the read-out process. As soon as it recognizes the busy state of the tdc (that means a page is waiting for read-out), it rewinds the page and extracts all hits and pushes the data into a FIFO. At the same time, the serializer generates some additional information for each event, stored in header and trailer words written to the FIFO alongside the hit data.</p>

<p align="center">
<img class="nr006" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_implementation/jTDC.png">
</p>

<p>After the page has been read-out, the serializer issues the restart command, so the jTDC can process new triggers again. The serializier fills two different FIFOs: An event FIFO which contains an entry for each stored tdc event (containing an event number and the event size), and a data FIFO, which actually contains the data. If the serializer is not able to push any more data in the FIFOs, because they are full (not read out), it simply stops processing (thus not issuing any readnext or restart commands).</p>

<p align="center">
<img class="nr007" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_implementation/serializer.png">
</p>

<p>The serializer got its name, because it actually has to serialize the parallel BRAM data. The data chunk it gets from the BRAM recorder after issuing a readnext command contains the input condition of ALL input channels at a certain time. Most channels are probably empty and the serializer has to find the ones which contain a hit and has to push them into the data FIFO (one FIFO entry per hit).</p>

<p>In order to get this done fast, the channels are pre-processed in groups of 16 and each group sorts the channels which contain hits to the top. The serializer queries each group and jumps to the next if done. By doing so, the serializer needs only 8 clk cycles to process a BRAM chunk containing just a single hit.</p>