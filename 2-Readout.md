If there is an event ready for readout, a read request to the EVENT-FIFO (0xbase8888) will return a 32bit word which contains its event number (highest 16 bits) and its event size (lowest 13 bits). Otherwise, it will return 0.

To obtain the actual event data, read as many 32bit words from the DATA-FIFO (0xbase4444) as indicated by the
event size. Each of these 32bit words contains two 16bit words of TDC data. The possible types of 16bit words
are as follows:

<table CELLPADDING="3" class="datafifo">
<tr><td><b>16bit word</b></td><td><b>15</b></td><td><b>14</b></td><td><b>13</b></td><td class="border-right"><b>12</b></td><td align="CENTER"><b>11 &nbsp; 10 &nbsp; 9 &nbsp; 8</b></td><td align="CENTER"><b>7 &nbsp; 6 &nbsp; 5 &nbsp; 4</b></td><td align="CENTER"><b>3 &nbsp; 2 &nbsp; 1 &nbsp; 0</b></td></tr>
<tr><td>HEADER1</td><td>1</td><td>1</td><td>0</td><td colspan="4" align="center">event size</td></tr>
<tr><td>HEADER2</td><td>1</td><td>1</td><td>1</td><td colspan="2" align="center">geoid</td><td colspan="2" align="center">bits per channel</td></tr>
<tr><td>HIT</td><td>0</td><td colspan="4" align="center">channel number</td><td colspan="2" align="center">high resolution sampling</td></tr>
<tr><td>CLOCK</td><td>1</td><td>0</td><td>0</td><td colspan="4" align="center">clock counts since trigger</td></tr>
<tr><td>FILLER</td><td>1</td><td>0</td><td>1</td><td>1</td><td colspan="3" align="center"></td></tr>
<tr><td>TRAILER</td><td>1</td><td>0</td><td>1</td><td>0</td><td colspan="1" align="center">Error Flags</td><td colspan="2" align="center">lowest 8 bit of event number</td></tr>
</table>

An event always starts with a HEADER1 word followed by a HEADER2 word and ends with a TRAILER word. If the TRAILER word is not 32bit aligned, a FILLER word is inserted before the TRAILER.

<p>After the two header words the hits of the event are send. The HIT word contains the channel number and the high resolution sampling information - the offset between the 200<i>MHz</i> sampling clock and the signal - but not the number of clock cycles since trigger. This information is send with the CLOCK word after the HIT word. If hits of different channels are within the same clock cycle, the clock information is send only once after the last hit of this group.</p>

<h2>Extracting the high resolution timing information</h2>

For each hit the jTDC provides a 13bit clock counter (coarse sampling information with 5<i>ns</i> resolution) and a 8bit high resolution information. These two information can be combined to get the full 21bit tdc time information:

<table CELLPADDING="3" class="combinedtime" ALIGN="CENTER">
<tr><td align="center">20 19 18 17 16</td><td align="center">15 14 13 12</td><td align="center">11 10 9 8</td><td align="center">7 6 5 4</td><td align="center">3 2 1 0</td></tr>
<tr><td align="center" colspan="3">200<i>MHz</i> clock sampling</td><td align="center" colspan="2">high resolution bin</td></tr>
</table>

Filling just the high resolution bin numbers of a larger set of tdc events into a histogram, produces a differential nonliniarity plot:

<p align="center">
<img class="nr008" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_sampling/entries_per_bin.png">
</p>

<p>Why are there two groups of filled bins? The coarse sampling is actually done at 400<i>MHz</i> and the result is transferred to the 200<i>MHz</i> system clock. The highest bit of the high resolution sampling information is simply the clock information (even/odd) of the 400<i>MHz</i> sampling clock with respect to the 200<i>MHz</i> system clock. Since both bin groups (0-78 and 128-206) are produced by the exact same tapped delay line inside the FPGA, they should have the same distribution.</p>

This allows to re-interpret the combined hit information with a course clock sampling of 400<i>MHz</i>:

<table CELLPADDING="3" class="combinedtime" align="center">
<tr><td align="center">20 19 18 17 16</td><td align="center">15 14 13 12</td><td align="center">11 10 9 8 7 </td><td align="center">6 5 4</td><td align="center">3 2 1 0</td></tr>
<tr><td align="center" colspan="3">400<i>MHz</i> clock sampling</td><td align="center" colspan="2">high resolution bin</td></tr>
</table>

This "merges" the two bin groups seen before and doubles the available statistics. 

<p><b>If we assume that the input data is white noise and that we have enough statistics, the merged high resolution bin distribution can be used to calculate the individual width of each bin: Normalize the integral of the merged histogram to 2.5<i>ns</i>. This is the main working principle of the jTDC.</b></p>

If the above data is merged and normalized to 2.5<i>ns</i>, the following integrated nonliniarity plot can be created:

<p align="center">
<img class="nr009" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_sampling/width_per_bin.png">
</p>

From this data one can obtain the time for each tdc bin. This offline calibration needs to be done for each tdc channel.

<h2>Error Flags</h2>

During an event, the following errors could be encoded into the error flags of the TRAILER word:

<table>
<tr><td><b>bit</b></td><td><b>error</b></td><td><b>description</b></td></tr>
<tr><td align="right">0</td><td>trigger&nbsp;during&nbsp;busy</td><td>There was at least one trigger while the TDC was still busy pushing the data from the BRAM into the DATA-FIFO. Such triggers are ignored.</td></tr>
<tr><td align="right">1</td><td>DATA&nbsp;FIFO&nbsp;overflow</td><td>The event was too large, some of the older hits of this event could not be pushed into the DATA-FIFO. These hits are lost.</td></tr>
<tr><td align="right">2</td><td>too&nbsp;old&nbsp;tdc&nbsp;data&nbsp;ignored</td><td>While pushing the data from the BRAM into the DATA-FIFO, the TDC encountered hits older than specified by the maximum trigger window limit. All hits older than this limit were ignored. (The first "to old" hit still makes it into the data.)</td></tr>
</table>