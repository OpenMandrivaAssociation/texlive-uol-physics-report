%global tl_name uol-physics-report
%global tl_revision 76924

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.1
Release:	%{tl_revision}.1
Summary:	A LaTeX document class for writing lab reports
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/uol-physics-report
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/uol-physics-report.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/uol-physics-report.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/uol-physics-report.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package provides physics students at the University of Oldenburg
with a prepared document class for writing laboratory reports for the
laboratory courses conducted by the Institute of Physics. The document
class consists of predefined margins and heading formats. Furthermore,
it presets the headers of the pages and excludes the titlepage and table
of contents from the page numbering.

