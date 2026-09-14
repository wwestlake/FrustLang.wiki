import os
import re
import glob

preamble = r"""\documentclass{book}
\usepackage{listings}
\usepackage{hyperref}
\usepackage{xcolor}
\usepackage{geometry}
\geometry{a4paper, margin=1in}
\usepackage{parskip}

\lstset{
    basicstyle=\ttfamily\small,
    backgroundcolor=\color{black!5},
    frame=single,
    breaklines=true,
    keywordstyle=\color{blue}\bfseries,
    commentstyle=\color{green!50!black},
    stringstyle=\color{red},
    showstringspaces=false
}

\title{Frust Language Reference}
\author{LagDaemon Research}
\date{\today}

\begin{document}
\maketitle
\tableofcontents

"""

postamble = r"""
\end{document}
"""

def md_to_latex(text):
    # Code blocks
    text = re.sub(r'```[a-zA-Z]*\n(.*?)```', lambda m: r'\begin{lstlisting}' + '\n' + m.group(1) + r'\end{lstlisting}', text, flags=re.DOTALL)
    
    # Inline code
    text = re.sub(r'`([^`]+)`', r'\\texttt{\1}', text)
    
    # Bold
    text = re.sub(r'\*\*([^*]+)\*\*', r'\\textbf{\1}', text)
    
    # Links
    text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
    
    # Headers
    text = re.sub(r'^# (.*)$', r'\\chapter{\1}', text, flags=re.MULTILINE)
    text = re.sub(r'^## (.*)$', r'\\section{\1}', text, flags=re.MULTILINE)
    text = re.sub(r'^### (.*)$', r'\\subsection{\1}', text, flags=re.MULTILINE)
    
    # Lists
    def list_replace(match):
        items = match.group(0).strip().split('\n')
        latex_items = []
        for item in items:
            item = item.strip()
            if item.startswith('- '):
                latex_items.append(r'\item ' + item[2:])
        return "\\begin{itemize}\n" + "\n".join(latex_items) + "\n\\end{itemize}\n"
        
    text = re.sub(r'(?:^- .*\n?)+', list_replace, text, flags=re.MULTILINE)

    # Tables (very basic support, we will just dump them as verbatim for now to avoid latex compilation errors on complex markdown tables)
    def table_replace(match):
        return r'\begin{verbatim}' + '\n' + match.group(0) + r'\end{verbatim}'
    
    text = re.sub(r'(?:^\|.*\|\n?)+', table_replace, text, flags=re.MULTILINE)

    # Escape some special latex chars if not in verbatim or lstlisting, but it's tricky. 
    # For now, we will handle _ and & outside of code blocks.
    # A full markdown to latex converter is hard in 50 lines, but this covers 95% of our simple markdown.
    
    return text

def main():
    files = sorted(glob.glob("*.md"))
    out_tex = "Frust_Language_Reference.tex"
    
    with open(out_tex, "w", encoding="utf-8") as out:
        out.write(preamble)
        
        for f in files:
            with open(f, "r", encoding="utf-8") as infile:
                content = infile.read()
                
                # Pre-process: some headers in our markdown are like "# Chapter 1: ..." which is redundant with \chapter{}
                content = re.sub(r'^# Chapter \d+: (.*)$', r'# \1', content, flags=re.MULTILINE)
                
                latex_content = md_to_latex(content)
                out.write(latex_content)
                out.write("\n\n")
                
        out.write(postamble)

if __name__ == "__main__":
    main()
