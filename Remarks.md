<ul>
<li>enable serializer look-ahead logic
<li>measure impact of look-ahead logic
<li>send coarse counter as slice header, not slice trailer
</ul>

<p>It also has to be checked, if the current implementation of "trigger-on-busy" is as desired. Every incomming trigger wil reset the clockcounter even if it is going to be ignored. Thus, when pushing the page int BRAM the next time it is possible, only the data since the last ignored trigger - not since the last valid trigger - is pushed into the FIFO.</p>

<table CELLPADDING="0" class="combinedtime" ALIGN="CENTER">
<tr><td><sub>20</sub></td><td><sub>19</sub></td><td><sub>18</sub></td><td><sub>17</sub></td><td><sub>16</sub></td><td><sub>15</sub></td><td><sub>14</sub></td><td><sub>13</sub></td><td><sub>12</sub></td><td><sub>11</sub></td><td><sub>10</sub></td><td><sub>9</sub></td><td><sub>8</sub></td><td><sub>7</sub></td><td><sub>6</sub></td><td><sub>5</sub></td><td><sub>4</sub></td><td><sub>3</sub></td><td><sub>2</sub></td><td><sub>1</sub></td><td><sub>0</sub></td></tr><tr><td align="center" colspan="13" class="green">13bit 200<i>MHz</i> clock sampling</td><td align="center" colspan="8" class="yellow">8bit high resolution</td></tr>
</table>
