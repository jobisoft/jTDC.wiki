<h2>EVENT FIFO @ 0xbase8888</h2>
If there is an event ready for readout, a read request to the EVENT-FIFO will return its event number and its event size. Otherwise, it will return 0. The event size will be in the lowest 13 bits, the event number will be in the highest 16 bits.

<h2>DATA FIFO @ 0xbase4444</h2>

To obtain the actual event data, read as many 32bit words from the DATA-FIFO as indicated by the
event size. Each of these 32bit words contains two 16bit words of TDC data. The possible types of 16bit words
are as follows:

<table class="datafifo">
<tr><td><b>16bit word</b></td><td><b>15</b></td><td><b>14</b></td><td><b>13</b></td><td class="border-right"><b>12</b></td><td><b>11</b></td><td><b>10</b></td><td><b>9</b></td><td class="border-right"><b>8</b></td><td><b>7</b></td><td><b>6</b></td><td><b>5</b></td><td class="border-right"><b>4</b></td><td><b>3</b></td><td><b>2</b></td><td><b>1</b></td><td><b>0</b></td></tr>
<tr><td>HEADER 1</td><td>1</td><td>1</td><td>0</td><td colspan="13" align="center">event size</td></tr>
<tr><td>HEADER 2</td><td>1</td><td>1</td><td>1</td><td colspan="5" align="center">geoid</td><td colspan="8" align="center">bits per channel</td></tr>
<tr><td>HIT</td><td>0</td><td colspan="7" align="center">channel number</td><td colspan="8" align="center">high resolution sampling</td></tr>
<tr><td>CLOCK</td><td>1</td><td>0</td><td>0</td><td colspan="13" align="center">clock counts since trigger</td></tr>
<tr><td>FILLER</td><td>1</td><td>0</td><td>1</td><td class="border-right">1</td><td>0</td><td>0</td><td>0</td><td class="border-right">0</td><td>0</td><td>0</td><td>0</td><td class="border-right">0</td><td>0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>TRAILER</td><td>1</td><td>0</td><td>1</td><td>0</td><td colspan="4" align="center">Error Flags</td><td colspan="8" align="center">lowest 8 bit of event number</td></tr>
</table>

An event always starts with a HEADER1 word followed by a HEADER2 word and ends with a TRAILER word. If the TRAILER word is not 32bit aligned, a FILLER word is inserted before the TRAILER.

<p>After the two header words the hits of this event are send. The HIT word contains the channel number and the high resolution sampling information - the offset between the 200Mhz sampling clock and the signal - but not the number of clock cycles since trigger. This information is send with the CLOCK word after the HIT word. If hits of different channels are within the same clock cycle, the clock information is send only once after the last hit of this group.</p>

<h2>Extracting the high resolution timing information</h2>

For each hit the jTDC provides a clock counter (coarse sampling information with 5 <i>ns</i> resolution) and a high resolution information, which is a bin number between 0 and 255. Filling the high resolution bin numbers of a larger set of tdc events into a histogram, produces a differential nonliniarity plot:

<img src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_sampling/entries_per_bin.png">

<b>If we assume that the input data is white noise and that we have enough statistics, this high resolution bin distribution can be used to calculate the individual with of each bin: Normalize the integral of this histogram to 5. This is the main working principle of the jTDC.</b>



