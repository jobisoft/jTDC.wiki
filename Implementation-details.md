This page provides details about the most important elements and concepts of the jTDC.

# BRAM recorder

<img align="right" src="https://raw.githubusercontent.com/jobisoft/jTDC/master/documentation/BRAM_recorder.png">

The central element of the jTDC is the BRAM recorder. Since most FPGAs feature lots of on-chip-memory (BRAM), the input status of each data channel (hit or no hit) is directly stored in the BRAM without doing any buffering, filtering or sorting. 

On Xilinx Spartan6 FPGAs, a single BRAM can be configured as 32x512, which provides storage for 512 32bit words (9 bit address space). Consider the following setup: 

* BRAM is driven by a 200MHz clock and is always in write mode.
* 9bit-BRAM-address is incremented on each clock cycle (looping after 512 cycles).
* Input status of 32 data channels are used as BRAM inputs.

This setup allows to reconstruct the input status of all 32 channels for the last 2500 ns (after the BRAM looped once). Since the input status of each channel is refreshed every 5ns, the BRAM recorder has a double pulse resolution of 5ns (if two hits are within 5ns, only one of them will be recorded).

# Trigger channel

A dedicated trigger channel is used to stop the recording. 

<img align="center" src="https://raw.githubusercontent.com/jobisoft/jTDC/master/documentation/simple_tdc.png">

A busy flag indicates, whether the tdc is recording or waiting for readout. The readout is controlled by sending "readnext" commands via VME, to decrement the 9bit-BRAM-address. The currently addressed memory cell can be read via VME. After all data has been read by rewinding the BRAM, a "restart" command is issued and the tdc switches back to recording mode.

During readout, this kind of tdc is not recording any data and is ignoring trigger inputs.

# Double page memory

The tdc should continue to record data during readout. This is achieved by using two independent memory areas. On a trigger input, the recording is not stopped but simply continued in a second memory page by flipping the page bit: The page bit is used as the 9th bit of the BRAM-read-address and the inverted page bit is used as the 9th bit of the BRAM-write-address. 

<img align="center" src="https://raw.githubusercontent.com/jobisoft/jTDC/master/documentation/doublepage_TDC.png">

By flipping the page bit, the former write-to-page becomes the read-from-page. To prevent further page flipping until the read-from-page has been readout completely, the page bit is locked until a "restart" command is send. So trigger inputs during readout will be ignored.

# High resolution sampling & encoding

...

<img align="center" src="https://raw.githubusercontent.com/jobisoft/jTDC/master/documentation/high_resolution_TDC.png">

...


# Serializer

...

<img align="center" src="https://raw.githubusercontent.com/jobisoft/jTDC/master/documentation/jTDC.png">

...

<img align="center" src="https://raw.githubusercontent.com/jobisoft/jTDC/master/documentation/serializer.png">

...