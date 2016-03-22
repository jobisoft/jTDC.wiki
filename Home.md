<!-- WIKIDOC CONFIG
--filename ../jTDC/documentation/jtdc-documentation.pdf
--page-size A4
--margin-top 2cm
--margin-left 2cm
--margin-bottom 2cm
--margin-right 2cm
--footer-font-name Verdana
--footer-font-size 9
--footer-spacing 10
--footer-right [page]
--print-media-type 
WIKIDOC CONFIG -->

<!-- WIKIDOC HTMLHEAD
<html>
<head>
<STYLE type='text/css'>
	html { font-family: Verdana, Geneva, sans-serif; font-size: 13px; }
	.covertitle { padding-top: 40%; text-align: right; font-size: 40px; }
	.generated { font-size: 12px; }

	table { border-collapse: collapse;  margin: 1em auto 1em auto; width: 90%;}	
	table { border: 1px solid #ccc; }
	
	/* 	As defined by --print-media-type, the PDF will use media print.
		The PNG however will use media screen. */
	@media screen {
		table {  margin-left: 0; margin-right: 0; }
	}

	tr td:first-child { border-right: 1px solid #ccc; width: 2.5cm !important;  }
	tr.topborder td { border-top: 1px solid #ccc; }
	table tr:first-child { background-color: #ddd; }
	table td { font-family: Verdana,Geneva,sans-serif; font-size: 8pt; vertical-align: top; padding: 5px; }

	h1 { page-break-before: always; font-size: 26.6px; }
	h2 { margin-top: 3ex; font-size: 20px; }
	h3 { margin-top: 3ex; 13.3px}

	table.datafifo td, table.combinedtime td { border:1px solid grey; text-align: center;}
	table.datafifo td:first-child { text-align: left; }
	table.datafifo tr:first-child td { font-weight: bold; }

	table.combinedtime td { text-align: center;  width: auto !important; }

	.green {background-color: #73e600;}
	.yellow {background-color: yellow;}
	.breakbefore { page-break-before: always; }
	.wiki_only { display: none; }

	img { padding: 5px; }
	img.bram_recorder { width:30%; padding: 10px; }
	img.simple_tdc { width:82%; }
	img.doublepage_TDC { width:82%; }
	img.TDL { width:70%; }
	img.jTDC { width:82%; }
	img.serializer { width:80%; padding: 20px 0 20px 0; }
	img.readout_inl { width:62%; padding: 0; }
	img.readout_dnl { width:62%; padding: 0; }
	img.lab { padding:0; }
</STYLE>
</head>
<body>
WIKIDOC HTMLHEAD -->

<!-- WIKIDOC HTMLFOOT
</body></html>
WIKIDOC HTMLFOOT -->

<!-- WIKIDOC COVER
<div class='covertitle'><b>jTDC</b> Documentation<br><span class='generated'>generated from jTDC github wiki: ###_WIKIDOC_GENDATE_###</span></div>
WIKIDOC COVER -->

<!-- WIKIDOC TOCXSL
<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="2.0"
                xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
                xmlns:outline="http://wkhtmltopdf.org/outline"
                xmlns="http://www.w3.org/1999/xhtml">
  <xsl:output doctype-public="-//W3C//DTD XHTML 1.0 Strict//EN"
              doctype-system="http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"
              indent="yes" />
  <xsl:template match="outline:outline">
    <html>
      <head>
        <title>Contents</title>
        <meta http-equiv="Content-Type" content="text/html; charset=utf-8" />
        <style>
          h1 {
            text-align: left;
            font-size: 26.6px;
            font-family: verdana;
          }
          div {border-bottom: 1px dashed rgb(200,200,200);}
          span {float: right;}
          li {list-style: none;}
          ul {
            font-size: 13px;
            font-family: verdana;
          }
          ul ul {font-size: 85%; }
          ul {padding-left: 0em; }
          ul ul {padding-left: 1em;}
          a {text-decoration:none; color: black;}
          ul li:last-child { margin-bottom:1em; }
        </style>
      </head>
      <body>
        <h1>Contents</h1>
        <ul><xsl:apply-templates select="outline:item/outline:item"/></ul>
      </body>
    </html>
  </xsl:template>
  <xsl:template match="outline:item">
     <li>
      <xsl:if test="(@title!='') and (@title!='Contents')">
        <div>
          <a>
            <xsl:if test="@link">
              <xsl:attribute name="href"><xsl:value-of select="@link"/></xsl:attribute>
            </xsl:if>
            <xsl:if test="@backLink">
              <xsl:attribute name="name"><xsl:value-of select="@backLink"/></xsl:attribute>
            </xsl:if>
            <xsl:value-of select="@title" /> 
          </a>
          <span> <xsl:value-of select="@page" /> </span>
        </div>
      </xsl:if>
      <ul>
        <xsl:comment>added to prevent self-closing tags in QtXmlPatterns</xsl:comment>
        <xsl:apply-templates select="outline:item"/>
      </ul>
    </li>
  </xsl:template>
</xsl:stylesheet>
WIKIDOC TOCXSL -->

<!-- end of config section -->

<!-- WIKIDOC PDFONLY
<h1>Preface</h1>
WIKIDOC PDFONLY -->

<p>The jTDC is an FPGA based high resolution TDC implemented on Xilinx Spartan 6 and compatible FPGAs. It is used at the BGO-OD experiment <a href="https://bgo-od.physik.uni-bonn.de/">(&#8599;)</a> located at the ELSA facility <a href="http://www-elsa.physik.uni-bonn.de/index_en.html">(&#8599;)</a> in Bonn/Germany.</p>

<p>This repository not only contains the sources for the core modules of the jTDC, but also two complete example implementations designed for the VFB6 FPGA board <a href="http://www.elbonn.de/cms/downloader.php?filename=ELB-VME-VFB6-Product-Description.pdf">(&#8599;)</a> manufactured by ELB <a href="http://www.elbonn.de/cms/item.php?theme=contact&language=en">(&#8599;)</a>. I will include any other working implementation for other FPGA boards, if provided.</p>

<p>Furthermore, this repository contains <i>jDaqLite</i>, which is a reference tool to configure, monitor and read-out the jTDC. It also contains <i>jAnalyzer</i>, which reads data files generated by jDaqLite, extracts the actual tdc data and generates some example plots.</p>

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
<li>Read-out during lifetime.</li>
<li>2 Trigger outputs available (logical OR of all input signals or subsets).</li> 
</ul>

<p>** These features are limited by the hardware (Xilinx Spartan 6) and cannot be easily improved. All other limits are limits by choice (only 17% of RAM resources used, so plenty of space for more channels/larger FIFOs).</p>
