<!-- WIKIDOC PDFONLY
<h1>###_WIKIDOC_TITLE_###</h1>
WIKIDOC PDFONLY -->

<p>If there is an event ready for readout, a read request to the EVENT-FIFO (0xbase8888) will return a 32bit word which contains its event number (highest 16 bits) and its event size (lowest 13 bits). Otherwise, it will return 0.</p>

<p>To obtain the actual event data, read as many 32bit words from the DATA-FIFO (0xbase4444) as indicated by the
event size. Each of these 32bit words contains two 16bit words of TDC data. The possible types of 16bit words
are as follows:</p>

<table class="wiki_only">
<tr><td><b>16bit word</b></td><td align="center"><b>15</b></td><td align="center"><b>14</b></td><td align="center"><b>13</b></td><td align="center"><b>12</b></td><td align="CENTER"><b>11 &nbsp; 10 &nbsp; 9 &nbsp; 8</b></td><td align="CENTER"><b>7 &nbsp; 6 &nbsp; 5 &nbsp; 4</b></td><td align="CENTER"><b>3 &nbsp; 2 &nbsp; 1 &nbsp; 0</b></td></tr>
<tr><td><b>HEADER1</b></td><td align="center">1</td><td align="center">1</td><td align="center">0</td><td colspan="4" align="center" class="yellow">event size</td></tr>
<tr><td><b>HEADER2</b></td><td align="center">1</td><td align="center">1</td><td align="center">1</td><td colspan="2" align="center" class="green">geoid</td><td colspan="2" align="center" class="yellow">bits per channel</td></tr>
<tr><td><b>HIT</b></td><td align="center">0</td><td colspan="4" align="center" class="green">channel number</td><td colspan="2" align="center" class="yellow">8bit high resolution sampling</td></tr>
<tr><td><b>CLOCK</b></td><td align="center">1</td><td align="center">0</td><td align="center">0</td><td colspan="4" align="center" class="yellow">13bit clock counter since trigger</td></tr>
<tr><td><b>FILLER</b></td><td align="center">1</td><td align="center">0</td><td align="center">1</td><td align="center">1</td><td colspan="3" align="center"></td></tr>
<tr><td><b>TRAILER</b></td><td align="center">1</td><td align="center">0</td><td align="center">1</td><td align="center">0</td><td colspan="1" align="center" class="green">error flags</td><td colspan="2" align="center" class="yellow">lowest 8 bit of event number</td></tr>
</table>

<!-- WIKIDOC PDFONLY
<table CELLPADDING="3" class="datafifo">
<tr><td><b>16bit word</b></td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td><b>HEADER1</b></td><td>1</td><td>1</td><td>0</td><td colspan="13" class="yellow">event size</td></tr>
<tr><td><b>HEADER2</b></td><td>1</td><td>1</td><td>1</td><td colspan="5" class="green">geoid</td><td colspan="8" class="yellow">bits per channel</td></tr>
<tr><td><b>HIT</b></td><td>0</td><td colspan="7" class="green">channel number</td><td colspan="8" class="yellow">8bit high resolution sampling</td></tr>
<tr><td><b>CLOCK</b></td><td>1</td><td>0</td><td>0</td><td colspan="13" class="yellow">13bit clock counter since trigger</td></tr>
<tr><td><b>FILLER</b></td><td>1</td><td>0</td><td>1</td><td>1</td><td colspan="12"></td></tr>
<tr><td><b>TRAILER</b></td><td>1</td><td>0</td><td>1</td><td>0</td><td colspan="4" class="green">error flags</td><td colspan="8" class="yellow">lowest 8 bit of event number</td></tr>
</table>
WIKIDOC PDFONLY -->



<p>An event always starts with a HEADER1 word followed by a HEADER2 word and ends with a TRAILER word. If the TRAILER word is not 32bit aligned, a FILLER word is inserted before the TRAILER.</p>

<p>After the two header words the hits of the event are send. The HIT word contains the channel number and the high resolution sampling information - the offset between the 200<i>MHz</i> sampling clock and the signal - but not the number of clock cycles since trigger. This information is send with the CLOCK word after the HIT word. If hits of different channels are within the same clock cycle, the clock information is send only once after the last hit of this group.</p>

<h2 class="breakbefore">2.1 Extracting time information from raw tdc data</h2>

<p>For each hit the jTDC provides a 13bit clock counter (coarse sampling information with 5<i>ns</i> resolution) and a 8bit high resolution information. These two information can be combined to get the full 21bit tdc time information:</p>

<table class="wiki_only">
<tr><td align="center">20 19 18 17 16</td><td align="center">15 14 13 12</td><td align="center">11 10 9 8</td><td align="center">7 6 5 4</td><td align="center">3 2 1 0</td></tr>
<tr><td align="center" colspan="3" class="green">13bit 200<i>MHz</i> clock sampling</td><td align="center" colspan="2" class="yellow">8bit high resolution</td></tr>
</table>

<!-- WIKIDOC PDFONLY
<table CELLPADDING="3" class="combinedtime">
<tr><td>20</td><td>19</td><td>18</td><td>17</td><td>16</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td colspan="13" class="green">13bit 200<i>MHz</i> clock sampling</td><td colspan="8" class="yellow">8bit high resolution</td></tr>
</table>
WIKIDOC PDFONLY -->


<p>Filling just the high resolution bin numbers of a larger set of tdc events into a histogram, produces a differential nonliniarity plot:</p>

<p align="center">
<img class="nr008" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_sampling/entries_per_bin.png">
</p>

<p>Why are there two groups of filled bins? The coarse sampling is actually done at 400<i>MHz</i> and the result is transferred to the 200<i>MHz</i> system clock. The highest bit of the high resolution sampling information is simply the clock information (even/odd) of the 400<i>MHz</i> sampling clock with respect to the 200<i>MHz</i> system clock. Since both bin groups (0-78 and 128-206) are produced by the exact same tapped delay line inside the FPGA, they should have the same distribution.</p>

<p>This allows to re-interpret the combined hit information with a course clock sampling of 400<i>MHz</i>:</p>

<table class="wiki_only">
<tr><td align="center">20 19 18 17 16</td><td align="center">15 14 13 12</td><td align="center">11 10 9 8 7 </td><td align="center">6 5 4</td><td align="center">3 2 1 0</td></tr>
<tr><td align="center" colspan="3" class="green">14bit 400<i>MHz</i> clock sampling</td><td align="center" colspan="2" class="yellow">7bit high resolution</td></tr>
</table>

<!-- WIKIDOC PDFONLY
<table CELLPADDING="3" class="combinedtime">
<tr><td>20</td><td>19</td><td>18</td><td>17</td><td>16</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td colspan="14" class="green">14bit 400<i>MHz</i> clock sampling</td><td colspan="7" class="yellow">7bit high resolution</td></tr>
</table>
WIKIDOC PDFONLY -->

<p>This "merges" the two bin groups seen before and doubles the available statistics.</p>

<p><b>If we assume that the input data is white noise and that we have enough statistics, the merged high resolution bin distribution can be used to calculate the individual width of each bin: Normalize the integral of the merged histogram to 2.5<i>ns</i>. This is the main working principle of the jTDC.</b></p>

<p class="breakbefore">If the given example data is merged and normalized to 2.5<i>ns</i>, the following integrated nonliniarity plot can be created:</p>

<p align="center">
<img class="nr009" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_sampling/width_per_bin.png">
</p>

<p>From this data one can obtain the time for each tdc bin. This offline calibration needs to be done for each tdc channel.</p>

<h2>2.2 Error Flags</h2>

<p>During an event, the following errors could be encoded into the error flags of the TRAILER word:</p>

<table>
<tr><td><b>bit</b></td><td><b>error</b></td><td><b>description</b></td></tr>
<tr><td align="right">0</td><td>trigger&nbsp;during&nbsp;busy</td><td>There was at least one trigger while the TDC was still busy pushing the data from the BRAM into the DATA-FIFO. Such triggers are ignored.</td></tr>
<tr><td align="right">1</td><td>DATA&nbsp;FIFO&nbsp;overflow</td><td>The event was too large, some of the older hits of this event could not be pushed into the DATA-FIFO. These hits are lost.</td></tr>
<tr><td align="right">2</td><td>too&nbsp;old&nbsp;tdc&nbsp;data&nbsp;ignored</td><td>While pushing the data from the BRAM into the DATA-FIFO, the TDC encountered hits older than specified by the maximum trigger window limit. All hits older than this limit were ignored. (The first "to old" hit still makes it into the data.)</td></tr>
</table>
