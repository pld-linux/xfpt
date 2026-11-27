#
# Conditional build:
%bcond_without	tests	# do not perform "make test"
#
Summary:	XML From Plain Text
Summary(pl.UTF-8):	XML z zwyklego tekstu
Name:		xfpt
Version:	1.00
Release:	1
License:	GPL v2+
Group:		Applications/Publishing/XML
Source0:	https://github.com/PhilipHazel/xfpt/archive/refs/tags/%{name}-%{version}.tar.gz
# Source0-md5:	b4538b265541ed7ec23166117e9d0097
Patch0:		%{name}-CVE-2024-43700.patch
URL:		https://github.com/PhilipHazel/xfpt
%{?with_tests:BuildRequires:	perl-base}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
xfpt is a program that reads a file of plain text that contains
relatively simple markup, and outputs an XML file. It is intended to
simplify the management of XML data. It is not a program that attempts
to turn a plain text document into XML. Markup within text is
introduced by ampersand characters, but is otherwise "soft". You can
define what follows the ampersand, for example, &" to generate a
"quote" element. There is also a macro facility that allows for higher
level concepts such as chapters, displays, tables, etc.

%description -l pl.UTF-8
xfpt to program, który czyta plik tekstowy zawierający relatywnie
proste znaczniki i tworzy plik XML. Jego intencją jest uproszczenia
zarządzania danymi XML. To nie jest program, który ma za zadanie
konwersje pliku tekstowego w XML. Znaczniki tekstu są poprzedzane
przez znaki et (&). Możesz zdefiniować co poprzedza et, na przykład &"
aby wygenerować "cytowany" wiersz. Zawiera także makro, które pozwala
na wyższy poziom pojęcia jak rozdziały, obrazki, tabele,etc.

%prep
%setup -q -n %{name}-%{name}-%{version}
%patch -P0 -p1

%build
%configure
%{__make}

%if %{with tests}
cd testing
PATH=.:$PATH ./runtest
cd ..
%endif

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	BINDIR=$RPM_BUILD_ROOT%{_bindir} \
	DATADIR=$RPM_BUILD_ROOT%{_datadir}/%{name} \
	MANDIR=$RPM_BUILD_ROOT%{_mandir}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/xfpt
%{_datadir}/xfpt
%{_mandir}/man1/xfpt.1*
