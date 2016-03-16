#!/bin/bash
cp -rf $1 $1.doc
cd $1.doc
sed -i 's@https://raw.githubusercontent.com/wiki/jobisoft/jTDC/@@g' *.md
sed -i 's@&#8599;@link@g' *.md
pandoc -r markdown_github -o ../$1.doc.pdf *.md
cd ..
rm -rf $1.doc