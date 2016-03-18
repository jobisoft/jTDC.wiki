<ul>
<li>enable serializer look-ahead logic
<li>measure impact of look-ahead logic
<li>send coarse counter as slice header, not slice trailer
</ul>

<p>It also has to be checked, if the current implementation of "trigger-on-busy" is as desired. Every incomming trigger wil reset the clockcounter even if it is going to be ignored. Thus, when pushing the page int BRAM the next time it is possible, only the data since the last ignored trigger - not since the last valid trigger - is pushed into the FIFO.</p>

<table CELLPADDING="3" class="combinedtime" ALIGN="CENTER">
<tr><td>20</td><td>19</td><td>18</td><td>17</td><td>16</td><td>15</td><td>14</td><td>13</td><td>12</td><td>11</td><td>10</td><td>9</td><td>8</td><td>7</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td align="center" colspan="13" class="green">13bit 200<i>MHz</i> clock sampling</td><td align="center" colspan="8" class="yellow">8bit high resolution</td></tr>
</table>
