<!-- WIKIDOC PDFONLY
<h1>###_WIKIDOC_TITLE_###</h1>
WIKIDOC PDFONLY -->

<p>If there is an event ready for read-out, a read request to the EVENT-FIFO (0xbase8888) will return a 32bit word which contains the event number (highest 16 bits) and the event size (lowest 13 bits). Otherwise, it will return 0.</p>

<p>To obtain the actual event data, read as many 32bit words from the DATA-FIFO (0xbase4444) as indicated by the
event size. Each of these 32bit words contains two 16bit words of TDC data. The possible types of 16bit words
are as follows:</p>

<p align="center" class="wiki_only">
<img class="img_datafifo" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/generated-images/datafifo.PNG">
</p>

<!-- WIKIDOC PDFONLY datafifo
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

<p>The header words are followed by the hits of the event. The HIT word contains the channel number and the high resolution sampling information - the offset between the 200<i>MHz</i> sampling clock and the signal - but not the number of clock cycles since trigger. This information is send with the CLOCK word after the HIT word. If hits of different channels are within the same clock cycle, the clock information is send only once after the last hit of this group.</p>

<h2>2.1 Extracting times from raw HIT and CLOCK words</h2>

<p>For each hit the jTDC provides a 13bit clock counter (coarse sampling at 200<i>MHz</i>) and a 8bit high resolution sampling information. These two information can be combined to get the full 21bit tdc time information:</p>

<p align="center" class="wiki_only">
<img class="200mhz" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/generated-images/200mhz.PNG">
</p>

<!-- WIKIDOC PDFONLY 200mhz
<table CELLPADDING="3" class="combinedtime">
<tr><td>20</td><td>19</td><td>18</td><td>17</td><td>16</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td colspan="13" class="green">13bit 200<i>MHz</i> clock sampling</td><td colspan="8" class="yellow">8bit high resolution</td></tr>
</table>
WIKIDOC PDFONLY -->

As described in the previous chapter, the coarse sampling was actually done at 400<i>MHz</i>, so bit #7 of the high resolution sampling information is simply the clock state of the 400<i>MHz</i> sampling clock and the true high resolution sampling information is only 7bit wide:</p>

<p align="center" class="wiki_only">
<img class="img_400mhz" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/generated-images/400mhz.PNG">
</p>

<!-- WIKIDOC PDFONLY 400mhz
<table CELLPADDING="3" class="combinedtime">
<tr><td>20</td><td>19</td><td>18</td><td>17</td><td>16</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td colspan="14" class="green">14bit 400<i>MHz</i> clock sampling</td><td colspan="7" class="yellow">7bit high resolution</td></tr>
</table>
WIKIDOC PDFONLY -->


<p class="breakbefore">Filling these reduced 7bit high resolution bin numbers of a larger set of tdc events into a histogram, produces a differential nonliniarity plot:</p>

<p align="center">
<img class="readout_dnl" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_labtests/dnl.pdf.jpg">
</p>

<p>If we assume that the input data is white noise and that we have enough statistics, the above bin distribution can be used to calculate the individual width of each bin by normalizing the integral of the histogram to 2.5<i>ns</i>:</p>

<p align="center">
<img  class="readout_inl" src="https://raw.githubusercontent.com/wiki/jobisoft/jTDC/img_labtests/inl.pdf.jpg">
</p>

<p>From this data one can obtain the time for each tdc bin. This offline calibration needs to be done for each tdc channel. For a detailed howto look at the source of <i>jAnalyzer</i>, which is doing just that.</p>

<h2>2.2 Error Flags</h2>

<p>During an event, the following errors could be encoded into the error flags of the TRAILER word:</p>

<table>
<tr><td><b>bit</b></td><td><b>error</b></td><td><b>description</b></td></tr>
<tr><td align="right">0</td><td>trigger&nbsp;during&nbsp;read-out</td><td>There was at least one trigger while the TDC was still busy pushing the data from the BRAM into the DATA-FIFO. Such triggers are ignored.</td></tr>
<tr><td align="right">1</td><td>data&nbsp;fifo&nbsp;overflow</td><td>The event was too large, some of the older hits of this event could not be pushed into the DATA-FIFO. These hits are lost.</td></tr>
<tr><td align="right">2</td><td>too&nbsp;old&nbsp;tdc&nbsp;data&nbsp;ignored</td><td>While pushing the data from the BRAM into the DATA-FIFO, the TDC encountered hits older than specified by the maximum trigger window limit. All hits older than this limit were ignored. (The first "to old" hit still makes it into the data.)</td></tr>
</table>
