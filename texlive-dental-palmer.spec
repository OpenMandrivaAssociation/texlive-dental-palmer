%global tl_name dental-palmer
%global tl_revision 79927
%global tl_version 2.0.0

Name:		texlive-%{tl_name}
Epoch:		1
Version:	%{tl_version}
Release:	%{tl_revision}.1
Summary:	Typeset Zsigmondy-Palmer dental notation with TikZ
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/dental-palmer
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/dental-palmer.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/dental-palmer.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{version}

%description
The dental-palmer distribution provides the palmer LaTeX package for
typesetting Zsigmondy-Palmer dental notation using TikZ. It provides the
\Palmer command with a key-value interface for alignment, spacing (gap-
ratio), midline-bar suppression (no-vert), and quadrant-order control
(no-reverse), plus \palmerset for document-wide defaults. It is intended
for dental professionals, educators, and researchers preparing clinical
and academic documents.

