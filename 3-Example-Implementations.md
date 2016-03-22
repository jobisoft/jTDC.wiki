<!-- WIKIDOC PDFONLY
<h1>###_WIKIDOC_TITLE_###</h1>
WIKIDOC PDFONLY -->

<p>All example implementations can be configured, monitored and read-out by <i>jDaqLite</i>.</p>

<p>At current, there are only two example implementations which are designed for the VFB6 FPGA board&nbsp;<a href="http://www.elbonn.de/cms/downloader.php?filename=ELB-VME-VFB6-Product-Description.pdf">(&#8599;)</a> manufactured by ELB&nbsp;<a href="http://www.elbonn.de/cms/item.php?theme=contact&language=en">(&#8599;)</a> with two different input card configurations. I will include any other working implementation for other FPGA boards, if provided.</p>

<p>The VFB6 board has the following I/O:</p>
<ul>
<li>3 mezzanine input/output card connectors</li>
<li>4 NIM connectors, each configurable as input or output</li>
</ul>

<p>The first VFB6 implementation (a.k.a. <a href="https://github.com/jobisoft/jTDC/wiki/3.1-VFB6-LVDS.md">VFB6-LVDS Version</a>) is designed for the LVDS INPUT cards (32 LVDS inputs per mezzanine, thus 96 channel in total), the second VFB6 implementation (a.k.a. <a href="https://github.com/jobisoft/jTDC/wiki/3.2-VFB6-DISC.md">VFB6-DISC Version</a>) is designed for the DISCRIMINATOR INPUT cards (16 analog inputs per mezzanine, thus 48 channels in total). The discriminators operate independent from the FPGA, it only receives the discriminated time-over-treshold (ToT) signal. The DISC version is recording both edges of the discriminated signal, to be able to extract the ToT information from the data.</p>

<p>Besides the 96 LVDS / 48 analog input channels, two of the NIM inputs are recorded by the TDC, one of them can be used as trigger input.</p>

