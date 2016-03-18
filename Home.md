<!-- WIKIDOC CONFIG
--filename jtdc-documentation.pdf
--page-size A4
--margin-top 2cm
--margin-left 2cm
--margin-bottom 2cm
--margin-right 2cm
WIKIDOC CONFIG -->

<!-- WIKIDOC HEAD
<html>
<head>
<STYLE type='text/css'>
	html { font-family: Verdana,Geneva,sans-serif; font-size: 10pt; }

	table { border-collapse: collapse;  margin: 1em 0 1em 0; width: 90%; margin-left: auto; margin-right: auto; }
	table { border: 1px solid #ccc; }
	tr td:first-child { border-right: 1px solid #ccc; width: 2.5cm !important;  }
	tr.topborder td { border-top: 1px solid #ccc; }
	table tr:first-child { background-color: #ddd; }
	table td { font-family: Verdana,Geneva,sans-serif; font-size: 8pt; vertical-align: top; padding: 5px; }

	.breakbefore, h1 { page-break-before: always; }
	h2 { margin-top: 3ex; }
	h3 { margin-top: 3ex; }

	table.datafifo td, table.combinedtime td { border:1px solid grey; }
	td.green {background-color: #73e600;}
	td.yellow {background-color: yellow;}



	img { padding: 5px; }
	img.nr001 { width:30%; padding: 10px; }
	img.nr002 { width:64%; }
	img.nr003 { width:80%; }
	img.nr004 { width:80%; }
	img.nr005 { width:76%; }
	img.nr006 { width:76%; }
	img.nr007 { width:80%; padding: 20px 0 20px 0; }
	img.nr008 { width:95%; padding: 0; }
	img.nr009 { width:95%; padding: 0; }
	.covertitle { padding-top: 40%; text-align: right; font-weight:bold; font-size: 30pt; }
	.generated { font-weight:normal; font-size: 9pt; }
</STYLE>
</head>
<body>
<div class='covertitle'>jTDC: Documentation<br><span class='generated'>generated from jTDC github wiki: ###_WIKIDOC_GENDATE_###</span></div>
<h1>Preface</h1>
WIKIDOC HEAD -->

<!-- WIKIDOC FOOT
</body></html>
WIKIDOC FOOT -->

The jTDC is an FPGA based high resolution TDC implemented on Xilinx Spartan 6 and compatible FPGAs. It is used at the BGO-OD experiment <a href="https://bgo-od.physik.uni-bonn.de/">(&#8599;)</a> located at the ELSA facility <a href="http://www-elsa.physik.uni-bonn.de/index_en.html">(&#8599;)</a> in Bonn/Germany. The first prototype was developed on a Xilinx Virtex 5 FPGA for the COMPASS experiment located at CERN.

As a proof of concept, this repository not only contains the sources for the core modules of the jTDC, but also two complete example implementations for the VFB6 FPGA board <a href="http://www.elbonn.de/cms/downloader.php?filename=ELB-VME-VFB6-Product-Description.pdf">(&#8599;)</a> manufactured by ELB <a href="http://www.elbonn.de/cms/item.php?theme=contact&language=en">(&#8599;)</a>. I will include any other working implementation for other FPGA boards, if provided.

<h2>General features of the jTDC</h2>

<ul>
<li>Up to 100 TDC channels per board with 40<i>ps</i> average bin size (30<i>ps</i> RMS **).</li>
<li>All inputs can be inverted.</li>
<li>Scalers (32bit @200<i>MHz</i>) for every input channel, which can also operate in duty cycle mode.</li>
<li>Scalers support a lifetime-count-mode, if DAQ provides a busy signal.</li>
<li>Maximum input rate without missing hits: 200<i>MHz</i> ** (valid for all inputs at the same time).</li>
<li>Minimum length of input signals: 3<i>ns</i> **</li>
<li>Double pulse resolution: 5<i>ns</i> **</li>
<li>Max hits per event stored in DATA-FIFO: 15.360, limiting the trigger window to 775<i>ns</i> at full rate on all channels (at lower rate limited by BRAM size to 1250<i>ns</i>).</li> 
<li>Readout during lifetime.</li>
<li>2 Trigger outputs available ** (logical OR of all input signals or subsets).</li> 
</ul>

** These features are limited by the hardware (Xilinx Spartan 6) and cannot be easily improved. All other limits are limits by choice (only 17% of RAM resources used, so plenty of space for more channels/larger FIFOs).
