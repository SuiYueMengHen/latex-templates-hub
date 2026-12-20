%% This is file `jphil.bst'
%%
%% Please submit bugs or your comments to latex-support@vtex.lt
%% Start subject with a "[JPHIL] bibtex: " + subject
%%

ENTRY
  { address
    author
    booktitle
    chapter
    edition
    editor
    howpublished
    institution
    journal
    key
    month
    note
    number
    organization
    pages
    publisher
    school
    series
    title
    type
    volume
    year
    doi
    url
  }
  {}
  { label.year extra.label sort.year sort.label }


INTEGERS { output.state before.all mid.sentence after.sentence
           after.block after.authors between.elements int return done str.length}

FUNCTION {init.state.consts}
{ #0 'before.all :=
  #1 'mid.sentence :=
  #2 'after.sentence :=
  #3 'after.block :=
  #4 'after.authors :=
  #5 'between.elements :=
}


STRINGS { s t u tmp1}

FUNCTION {output.nonnull}
{ 's :=
  output.state mid.sentence =
    { " " * write$ }
    { output.state after.block =
        { add.period$ write$
          newline$
        }
        {
          output.state after.authors =
          { ": " * write$}
          { output.state between.elements =
              { ", " * write$ }
              { output.state before.all =
                   'write$
                  { add.period$ " " * write$ newline$}
                  if$
              }
              if$
          }
          if$
        }
      if$
      mid.sentence 'output.state :=
    }
  if$
  s
}

FUNCTION {output}
{ duplicate$ empty$
    'pop$
    'output.nonnull
  if$
}

FUNCTION {output2}
{
  duplicate$ empty$
    'pop$
    {
    write$
    }
  if$
}

FUNCTION {output.check}
{ 't :=
  duplicate$ empty$
    { pop$ "empty " t * " in " * cite$ * warning$ }
    'output.nonnull
  if$
}

FUNCTION {output.colon}
{ after.authors 'output.state := }


FUNCTION {insert.comma}
{ output.state before.all =
    'skip$
    { between.elements 'output.state := }
  if$
}

FUNCTION {output.comma}
{ output.state before.all =
    'skip$
    { between.elements 'output.state := }
  if$
  output
}

FUNCTION {new.sentence}
{ output.state after.block =
    'skip$
    { output.state before.all =
        'skip$
        { after.sentence 'output.state := }
      if$
    }
  if$
}


FUNCTION {not}
{   { #0 }
    { #1 }
  if$
}

FUNCTION {and}
{   'skip$
    { pop$ #0 }
  if$
}

FUNCTION {or}
{   { pop$ #1 }
    'skip$
  if$
}


FUNCTION {output.year.check}
{ year empty$
     { "empty year in " cite$ * warning$ }
     { write$
        " (" 
        month empty$
          'skip$
          { month * " " * }
        if$
        year * extra.label *
        ")" *
       mid.sentence 'output.state :=
     }
  if$
}


FUNCTION {string.in.url}{
      'tmp1 :=
      url 't :=
      #0 'return :=
      #0 'done :=
      tmp1 text.length$ 'str.length :=
        { done not
          t empty$ not
          and
        }
        { t #1 str.length substring$ tmp1 =
            { #1 'return := 
              #1 'done := 
            }
            { t text.length$ str.length = 
                {#1 'done := }
                {t #2 global.max$ substring$ 't := }
              if$
            }
          if$
        }
      while$
      return 

}


FUNCTION {doi.in.url}{
  doi empty$
    {#0}
    {doi string.in.url}
  if$
}

FUNCTION {format.url}
{ url empty$
    'skip$
    {doi.in.url #1 =
       'skip$
       {"\url{" url * "}" * output.comma }
     if$   
    } 
  if$
}

FUNCTION {fix.doi.doimain}{
 't := % content
  t text.length$ #10 >
    {
      t #1 #10 substring$ "http://dx." = 
        {
          "https://" t #11 global.max$ substring$ * 't :=
        }
        {
          t #1 #4 substring$ "http" = 
            'skip$
            { "https://doi.org/" t * 't := }
          if$
        }
      if$ 
    }
    'skip$
  if$ 
  t 
}

FUNCTION {format.doi}
{ "\href{" doi fix.doi.doimain * "}{" * doi * "}" * 
}

FUNCTION {fin.entry}
{ 
  note empty$
    'skip$
    {note output.comma}
  if$  
  
  doi empty$
    'skip$
    {format.doi output.comma}
  if$  
  
  format.url 
  
  write$
  newline$
}

FUNCTION {new.line}
{ 
  "" output newline$
}
FUNCTION {new.block}
{ output.state before.all =
    'skip$
    { after.block 'output.state := }
  if$
}

FUNCTION {field.or.null}
{ duplicate$ empty$
    { pop$ "" }
    'skip$
  if$
}


FUNCTION {textit}
{ duplicate$ empty$
    { pop$ "" }
    { "\textit{" swap$ * "}" * }
  if$
}


INTEGERS { nameptr namesleft numnames }

FUNCTION {format.names}
{ 's :=
  #1 'nameptr :=              
  s num.names$ 'numnames :=   
  numnames 'namesleft :=
    { namesleft #0 > }

    { 
      s nameptr "{ff }{vv~}{ll}{, jj}" format.name$ 't :=
      nameptr #1 >
        { namesleft #1 >
              { ", " * t * }
              { numnames #2 >
                  { "," * }
                  'skip$
                if$
                t "others" =
                    { " et~al." * }
                    { " and " * t * } 
                  if$
               }
               if$
             }
            't
        if$
        nameptr #1 + 'nameptr :=          
        namesleft #1 - 'namesleft :=      
    }
  while$
}

FUNCTION {my.full.label}
{ 's :=
  #1 'nameptr :=               
  s num.names$ 'numnames :=    
  numnames 'namesleft :=
    { namesleft #0 > }

    { s nameptr "{vv~}{ll}" format.name$ 't :=  
      nameptr #1 >
        { namesleft #1 >
              { ", " * t * }
              { numnames #2 >
                  { "," * }
                  'skip$
                if$
                t "others" =
                    { " et~al." * }
                    { " and " * t * } 
                  if$
               }
               if$
             }
            't
        if$
        nameptr #1 + 'nameptr :=          
        namesleft #1 - 'namesleft :=      
    }
  while$

}



FUNCTION {format.key}
{ empty$
    { key field.or.null }
    { "" }
  if$
}

FUNCTION {format.editors}
{ editor empty$
    { "" }
    { editor format.names
      editor num.names$ #1 >
        { ", eds." * }
        { ", ed." * }
      if$
    }
  if$
  output insert.comma
}

FUNCTION {format.authors}
{ author empty$
    { editor empty$
        {   
          organization empty$
            {
              institution empty$
                {
                  howpublished empty$
                     'skip$
                     { howpublished output insert.comma}
                  if$
                }
                { institution output insert.comma}
              if$
            }
            { organization output insert.comma}
          if$
        }
        'format.editors 
      if$
    }
    { author format.names output insert.comma }
  if$
}

FUNCTION {format.main.title}
{ title empty$
    'skip$
    { "``" title * ",''" * output }
  if$
}


FUNCTION {n.dashify}
{ 't :=
  ""
    { t empty$ not }
    { t #1 #1 substring$ "-" =
    { t #1 #2 substring$ "--" = not
        { "--" *
          t #2 global.max$ substring$ 't :=
        }
        {   { t #1 #1 substring$ "-" = }
        { "-" *
          t #2 global.max$ substring$ 't :=
        }
          while$
        }
      if$
    }
    { t #1 #1 substring$ *
      t #2 global.max$ substring$ 't :=
    }
      if$
    }
  while$
}

FUNCTION {format.btitle}
{ title empty$
    'skip$
    { title textit output new.line}
  if$
  edition empty$
    'skip$
    { edition " ed." * insert.comma output }
  if$
}

FUNCTION {tie.or.space.connect}
{ duplicate$ text.length$ #3 <
    { "~" }
    { " " }
  if$
  swap$ * *
}

FUNCTION {either.or.check}
{ empty$
    'pop$
    { "can't use both " swap$ * " fields in " * cite$ * warning$ }
  if$
}

FUNCTION {format.bvolume}
{ volume empty$
    'skip$
    { "Volume" volume tie.or.space.connect 
      series empty$
        'skip$
        { " of " * series textit * }
      if$
      "volume and number" number either.or.check
      output.comma
    }
  if$
}

FUNCTION {format.address.publisher.year}
{
  "("
      address empty$
        'skip$
        { address  *
          publisher empty$
            'skip$
            {": " *}
          if$
        }
      if$
      publisher empty$
        'skip$
        {publisher *}
      if$
      
      year empty$
        {""}
        { publisher empty$ address empty$ and
            'skip$
            {", " *}
          if$
        year
        }
      if$
  ")" * *
  output newline$
}

FUNCTION {format.number.series}
{ volume empty$
    { number empty$
        { 
          series empty$
            'skip$
            { series output.comma}
          if$
        
        }
        {
          "Number" 
          number tie.or.space.connect
          series empty$
            { "there's a number but no series in " cite$ * warning$ }
            { " in " * series * }
          if$
          output.comma
        }
      if$
      
    }
    'skip$
  if$
}

INTEGERS { multiresult }

FUNCTION {multi.page.check}
{ 't :=
  #0 'multiresult :=
    { multiresult not
      t empty$ not
      and
    }
    { t #1 #1 substring$
      duplicate$ "-" =
      swap$ duplicate$ "," =
      swap$ "+" =
      or or
    { #1 'multiresult := }
    { t #2 global.max$ substring$ 't := }
      if$
    }
  while$
  multiresult
}

STRINGS { a b p f l range first last i j v }

FUNCTION {is.num}
{ chr.to.int$
  duplicate$ "0" chr.to.int$ < not
  swap$ "9" chr.to.int$ > not and
}

FUNCTION {find.integer}
{ 't :=
  #0 'int :=
    { int not
      t empty$ not
      and
    }
    { t #1 #1 substring$ 's :=
      s is.num 
        {#1 'int :=}
        { t #2 global.max$ substring$ 't := }
      if$
    }
  while$
  int 
}

FUNCTION {shorten.last.page}
{
  j 'a :=          % copy first page
  v 'b :=          % copy last page

  { a empty$ not
    b empty$ not
    and
    a #1 #1 substring$
    b #1 #1 substring$
    =
    and
  }
  { a #2 global.max$ substring$ 'a :=
    b #2 global.max$ substring$ 'b :=
  }
  while$

  b
}

FUNCTION {do.pages}
{'t :=
  "" 'j :=
  "" 'v :=
    {t empty$ not}
    { t #1 #1 substring$  's :=
      s is.num not
      s "," = not
      and
        { "" j = 
            {
              t #2 global.max$ substring$ 't :=
            }
            {t find.integer 
                { t  'v := }
                'skip$
              if$
              "" 't := 
            }
          if$ 
        }
        { j  s * 'j :=
            t #2 global.max$ substring$ 't := 
        }
      if$
    }
  while$
  j  
  v "" =
    'skip$
    {"--"  * shorten.last.page * }
  if$
}


FUNCTION {format.pages}
{ pages empty$
  { "" }
  {
    "pp. " pages n.dashify do.pages *
  }
  if$
}

FUNCTION {format.jour.vol}
{ journal empty$
    'skip$
    { journal textit output
      %output insert.comma  
      newline$  
    }
  if$
  
  volume empty$
     'skip$
     { insert.comma "\textsc{\romannumeral " volume * "}" *  output  newline$ }
  if$
   
  
  number empty$  
    'skip$
    { insert.comma number output }
  if$
  
  output.year.check 
  
  pages empty$
    'skip$ 
    {output.colon pages n.dashify do.pages output.nonnull }
  if$
}

FUNCTION {format.chapter.pages}
{ chapter empty$
    'format.pages
    { type empty$
        { "Chapter" } 
        { type "t" change.case$ }
      if$
      chapter tie.or.space.connect
      pages empty$
        {"page numbers missing in " cite$ * warning$} 
        { ", " * format.pages * }
      if$
    }
  if$
}

FUNCTION {format.in.ed.booktitle}
{ editor empty$ author empty$ or booktitle empty$ and
    'skip$
    {"in" output newline$}
  if$
  
  editor empty$ author empty$ or  
    'skip$
    {format.editors }
  if$
  
  booktitle empty$
    'skip$
    {
      "\textit{" booktitle *
        volume empty$
          'skip$
          {", Volume~"  * volume *}
        if$
         "}" * 
      output 
      editor empty$
        'skip$
        'newline$ 
      if$
    }
  if$
  
}

FUNCTION {format.thesis.type}
{ type empty$
    'skip$
    { pop$
      type "t" change.case$
    }
  if$
}

FUNCTION {format.tr.number}
{ type empty$
    { "Technical Report" }
    'type
  if$
  number empty$
    { "t" change.case$ }
    { number tie.or.space.connect }
  if$
}

FUNCTION {format.article.crossref}
{ "See"
  "\citeN{" * crossref * "}" *
}

FUNCTION {format.crossref.editor}
{ editor #1 "{vv~}{ll}" format.name$
  editor num.names$ duplicate$
  #2 >
    { pop$ " et~al." * }
    { #2 <
    'skip$
    { editor #2 "{ff }{vv }{ll}{ jj}" format.name$ "others" =
        { " et~al." * }
        { " and " * editor #2 "{vv~}{ll}" format.name$ * }
      if$
    }
      if$
    }
  if$
}

FUNCTION {format.book.crossref}
{ volume empty$
    { "empty volume in " cite$ * "'s crossref of " * crossref * warning$
      "In "
    }
    { "Volume" volume tie.or.space.connect % gnp - changed to mixed case
      " of " *
    }
  if$
  editor empty$
  editor field.or.null author field.or.null =
  or
    { key empty$
    { series empty$
        { "need editor, key, or series for " cite$ * " to crossref " *
          crossref * warning$
          "" *
        }
        { "{\em " * series * "\/}" * }
      if$
    }
    { key * }
      if$
    }
    { format.crossref.editor * }
  if$
  " \citeN{" * crossref * "}" *
}

FUNCTION {format.incoll.inproc.crossref}
{ "See"
  " \citeN{" * crossref * "}" *
}

% format.lab.names:
%
% determines "short" names for the abbreviated author information.
% "Long" labels are created in calc.label, using the routine my.full.label
% to format author and editor fields.
%
% There are 4 cases for labels.   (n=3 in the example)
% a) one author             Foo
% b) one to n               Foo, Bar and Baz
% c) use of "and others"    Foo, Bar et al.
% d) more than n            Foo et al.
%
FUNCTION {format.lab.names}
{ 's :=
  s num.names$ 'numnames :=
  numnames #2 >    % change number to number of others allowed before
       % forcing "et al".
    { s #1 "{vv~}{ll}" format.name$ " et~al." * }
    {
      numnames #1 - 'namesleft :=
      #2 'nameptr :=
      s #1 "{vv~}{ll}" format.name$
  { namesleft #0 > }
  { nameptr numnames =
      { s nameptr "{ff }{vv }{ll}{ jj}" format.name$ "others" =
    { " et~al." * }
    { " and " * s nameptr "{vv~}{ll}" format.name$ * }
        if$
      }
      { ", " * s nameptr "{vv~}{ll}" format.name$ * }
    if$
    nameptr #1 + 'nameptr :=
    namesleft #1 - 'namesleft :=
  }
      while$
    }
  if$
}

FUNCTION {author.key.label}
{ author empty$
    { key empty$
          { "no key, author in " cite$ * warning$
            cite$ #1 #3 substring$ }
         'key
      if$
    }
    { author format.lab.names }
  if$
}

FUNCTION {editor.key.label}
{ editor empty$
    { key empty$
          { "no key, editor in " cite$ * warning$
            cite$ #1 #3 substring$ }
          'key
        if$
     }
     { editor format.lab.names }
  if$
}

FUNCTION {author.key.organization.label}
{ author empty$
    { organization empty$
  { key empty$
      { "no key, author or organization in " cite$ * warning$
              cite$ #1 #3 substring$ }
      'key
    if$
  }
        { organization }
      if$
    }
    { author format.lab.names }
  if$
}

FUNCTION {editor.key.organization.label}
{ editor empty$
    { organization empty$
  { key empty$
      { "no key, editor or organization in " cite$ * warning$
              cite$ #1 #3 substring$ }
      'key
    if$
  }
        { organization }
      if$
    }
    { editor format.lab.names }
  if$
}

FUNCTION {author.editor.key.label}
{ author empty$
    { editor empty$
          { key empty$
               { "no key, author, or editor in " cite$ * warning$
                 cite$ #1 #3 substring$ }
             'key
           if$
         }
          { editor format.lab.names }
      if$
    }
    { author format.lab.names }
  if$
}

FUNCTION {calc.label}
{ type$ "book" =
  type$ "inbook" =
  or
    'author.editor.key.label
    { type$ "proceedings" =
  'editor.key.organization.label
  { type$ "manual" =
      'author.key.organization.label
      'author.key.label
    if$
  }
      if$
    }
  if$

  author empty$  
    { editor empty$
        { organization empty$
           { "no author, editor, or organization in " cite$ * warning$
             "??" }
           { organization }
           if$
        }
        { editor my.full.label }
        if$
    }
    { author my.full.label }
  if$
  

  "}{" * swap$ * "}{" *

  % save the year for sort processing afterwards (adding a, b, c, etc.)
  %
  year field.or.null purify$ #-1 #4 substring$
  'label.year :=
}

FUNCTION {make.bibitem.label}
{ 

  author empty$  
    { editor empty$
        { organization empty$
           { "no author, editor, or organization in " cite$ * warning$
             "??" }
           { organization }
           if$
        }
        { editor my.full.label }
        if$
    }
    { author my.full.label }
  if$
  
  't :=
  
   t "(" * sort.year * ")" * t *
    booktitle empty$ journal empty$ and 
      {
        title empty$
          'skip$
          { ", \textit{" * title * "}, \textit{op. cit.}" * } 
        if$
      }  
      { ", ``" * title * ",'' \textit{op. cit.}" * }
    if$

    write$ 
 
%% format citing label as 
%%  \bibitem[Cantini(1989)Cantini, ``Notes on Formal Theories of Truth,'' \textit{op. cit.}]}{...} 

% save the year for sort processing afterwards (adding a, b, c, etc.)
%
  year field.or.null purify$ #-1 #4 substring$ 'label.year :=
}


FUNCTION {output.bibitem}
{ newline$

  "\bibitem[" write$
  make.bibitem.label
  "]{" write$
       cite$ write$
  "}" write$
  newline$
  ""
  before.all 'output.state :=
}

FUNCTION {article}
{ output.bibitem
  format.authors
  author format.key output      
  format.main.title
  
  title empty$ 
    'skip$
    'new.line
  if$
  
  format.jour.vol 
  fin.entry
}

FUNCTION {book}
{ output.bibitem
  format.authors
  format.btitle
  
  format.bvolume 
  format.number.series 
  format.address.publisher.year 
      
  fin.entry
}

FUNCTION {booklet} { book }
FUNCTION {manual} { book }
FUNCTION {proceedings} { book }


FUNCTION {incollection}
{ output.bibitem
  format.authors
  author format.key output       % added

  format.main.title  
  
  title empty$ 
    'skip$
    'new.line
  if$
  
  format.in.ed.booktitle 
  format.number.series 

  format.address.publisher.year
  insert.comma
  format.chapter.pages output

  fin.entry
}

FUNCTION {inproceedings} { incollection }
FUNCTION {conference} { incollection }
FUNCTION {inbook} { incollection }
FUNCTION {misc} { incollection }


FUNCTION {phdthesis}
{ output.bibitem
  format.authors
  author format.key output      
  format.main.title 

  title empty$ 
    'skip$
    'new.line
  if$
  
  type$ "mastersthesis"  =
    {"Master's thesis"}
    {"Ph.\ D. thesis"}
  if$   
  format.thesis.type output new.line
   
  school output.comma
  address output.comma
  output.year.check 
  fin.entry
}
FUNCTION {mastersthesis}{phdthesis}


FUNCTION {techreport}
{ output.bibitem
  format.authors
  author format.key output      
  format.main.title  
  title empty$ 
    'skip$
    'new.line
  if$
  
  format.tr.number output  new.line
  
  institution output.comma
  address output.comma
  output.year.check 
  fin.entry
}

FUNCTION {default.type} { book }

MACRO {jan} {"January"}

MACRO {feb} {"February"}

MACRO {mar} {"March"}

MACRO {apr} {"April"}

MACRO {may} {"May"}

MACRO {jun} {"June"}

MACRO {jul} {"July"}

MACRO {aug} {"August"}

MACRO {sep} {"September"}

MACRO {oct} {"October"}

MACRO {nov} {"November"}

MACRO {dec} {"December"}

MACRO {acmcs} {"ACM Computing Surveys"}

MACRO {acta} {"Acta Informatica"}

MACRO {ai} {"Artificial Intelligence"}

MACRO {cacm} {"Communications of the ACM"}

MACRO {ibmjrd} {"IBM Journal of Research and Development"}

MACRO {ibmsj} {"IBM Systems Journal"}

MACRO {ieeese} {"IEEE Transactions on Software Engineering"}

MACRO {ieeetc} {"IEEE Transactions on Computers"}

MACRO {ieeetcad}
 {"IEEE Transactions on Computer-Aided Design of Integrated Circuits"}

MACRO {ipl} {"Information Processing Letters"}

MACRO {jacm} {"Journal of the ACM"}

MACRO {jcss} {"Journal of Computer and System Sciences"}

MACRO {scp} {"Science of Computer Programming"}

MACRO {sicomp} {"SIAM Journal on Computing"}

MACRO {tocs} {"ACM Transactions on Computer Systems"}

MACRO {tods} {"ACM Transactions on Database Systems"}

MACRO {tog} {"ACM Transactions on Graphics"}

MACRO {toms} {"ACM Transactions on Mathematical Software"}

MACRO {toois} {"ACM Transactions on Office Information Systems"}

MACRO {toplas} {"ACM Transactions on Programming Languages and Systems"}

MACRO {tcs} {"Theoretical Computer Science"}

READ

FUNCTION {sortify}
{ purify$
  "l" change.case$
}

INTEGERS { len }

FUNCTION {chop.word}
{ 's :=
  'len :=
  s #1 len substring$ =
    { s len #1 + global.max$ substring$ }
    's
  if$
}



FUNCTION {sort.format.names}
{ 's :=
  #1 'nameptr :=
  ""
  s num.names$ 'numnames :=
  numnames 'namesleft :=
    { namesleft #0 > }
    { nameptr #1 >
          { "   " * }
         'skip$
      if$
      s nameptr "{vv{ } }{ll{ }}{  f{ }}{  jj{ }}" format.name$ 't :=
      nameptr numnames = t "others" = and
          { " et~al" * }
          { t sortify * }
      if$
      nameptr #1 + 'nameptr :=
      namesleft #1 - 'namesleft :=
    }
  while$
}

FUNCTION {sort.format.title}
{ 't :=
  "A " #2
    "An " #3
      "The " #4 t chop.word
    chop.word
  chop.word
  sortify
  #1 global.max$ substring$
}

FUNCTION {author.sort}
{ author empty$
    { key empty$
         { "to sort, need author or key in " cite$ * warning$
           "" }
         { key sortify }
      if$
    }
    { author sort.format.names }
  if$
}

FUNCTION {editor.sort}
{ editor empty$
    { key empty$
         { "to sort, need editor or key in " cite$ * warning$
           ""
         }
         { key sortify }
      if$
    }
    { editor sort.format.names }
  if$
}

FUNCTION {author.editor.sort}
{ author empty$
    { "missing author in " cite$ * warning$
      editor empty$
         { key empty$
             { "to sort, need author, editor, or key in " cite$ * warning$
               ""
             }
             { key sortify }
           if$
         }
         { editor sort.format.names }
      if$
    }
    { author sort.format.names }
  if$
}

FUNCTION {author.organization.sort}
{ author empty$
    { organization empty$
  { key empty$
      { "to sort, need author, organization, or key in " cite$ * warning$
        ""
      }
      { key sortify }
    if$
  }
  { organization sortify }
      if$
    }
    { author sort.format.names }
  if$
}

FUNCTION {editor.organization.sort}
{ editor empty$
    { organization empty$
  { key empty$
      { "to sort, need editor, organization, or key in " cite$ * warning$
        ""
      }
      { key sortify }
    if$
  }
  { organization sortify }
      if$
    }
    { editor sort.format.names }
  if$
}

FUNCTION {presort}
{ calc.label sortify 
  year field.or.null purify$ #-1 #4 substring$ * 
  "    "
  *
  type$ "book" =
  type$ "inbook" =
  or
    'author.editor.sort
    { type$ "proceedings" =
  'editor.organization.sort
  { type$ "manual" =
      'author.organization.sort
      'author.sort
    if$
  }
      if$
    }
  if$
  #1 entry.max$ substring$        
  'sort.label :=                  
  sort.label                      
  *
  "    "
  *
  title field.or.null
  sort.format.title
  *
  #1 entry.max$ substring$
  'sort.key$ :=
}

ITERATE {presort}

SORT             % by label, year, author/editor, title

STRINGS { last.label next.extra }

INTEGERS { last.extra.num }

FUNCTION {initialize.extra.label.stuff}
{ #0 int.to.chr$ 'last.label :=
  "" 'next.extra :=
  #0 'last.extra.num :=
}

FUNCTION {forward.pass}
{ last.label
  calc.label year field.or.null purify$ #-1 #4 substring$ * 
  #1 entry.max$ substring$ =     
     { last.extra.num #1 + 'last.extra.num :=
       last.extra.num int.to.chr$ 'extra.label :=
     }
     { "a" chr.to.int$ 'last.extra.num :=
       "" 'extra.label :=
       calc.label year field.or.null purify$ #-1 #4 substring$ *
       #1 entry.max$ substring$ 'last.label := 
     }
  if$
}

FUNCTION {reverse.pass}
{ next.extra "b" =
    { "a" 'extra.label := }
     'skip$
  if$
  label.year extra.label * 'sort.year :=
  extra.label 'next.extra :=
}

EXECUTE {initialize.extra.label.stuff}

ITERATE {forward.pass}

REVERSE {reverse.pass}

FUNCTION {bib.sort.order}
{ sort.label
  "    "
  *
  year field.or.null sortify
  *
  "    "
  *
  title field.or.null
  sort.format.title
  *
  #1 entry.max$ substring$
  'sort.key$ :=
}

ITERATE {bib.sort.order}

SORT             

FUNCTION {begin.bib}

{ preamble$ empty$
    'skip$
    { preamble$ write$ newline$ }
  if$
  "\begin{thebibliography}{}" write$ newline$
  "% BibTex style file: jphil.bst, 2026-04-09" write$ newline$
}


EXECUTE {begin.bib}

EXECUTE {init.state.consts}

ITERATE {call.type$}

FUNCTION {end.bib}
{ newline$
  "\end{thebibliography}" write$ newline$
}

EXECUTE {end.bib}

