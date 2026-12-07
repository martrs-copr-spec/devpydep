%{?!python3_pkgversion:%global python3_pkgversion 3}

%global srcname pdfreader

Name:           python-%{srcname}
Version:        0.3.1
Release:        2%{?dist}
Summary:        Read-only Pyhon PDF parser
License:        MIT
URL:            https://github.com/maxpmaxp/pdfreader
Source0:        https://github.com/maxpmaxp/pdfreader/archive/refs/tags/%{version}.tar.gz#/%{srcname}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  python%{python3_pkgversion}-devel
BuildRequires:  python%{python3_pkgversion}-setuptools
BuildRequires:  python%{python3_pkgversion}-wheel
BuildRequires:  python%{python3_pkgversion}-bitarray
BuildRequires:  python%{python3_pkgversion}-dateutil
BuildRequires:  python%{python3_pkgversion}-pycryptodomex

%generate_buildrequires
%pyproject_buildrequires -r


%define _description %{expand:
**pdfreader** is a read-only Python PDF parser for applications that need the
contents encoded in a PDF, rather than a visual PDF-to-text or document-editing
tool. It parses PDF structure directly and can decode page content into text
fragments, expose images, forms, and annotations, and inspect metadata, fonts,
CMaps, and other PDF objects without an external PDF engine.
}
%description
%_description


%package -n python%{python3_pkgversion}-%{srcname}
Summary:        %{summary}
%{?python_provide:%python_provide python3-%{srcname}}


%description -n python%{python3_pkgversion}-%{srcname}
%_description


%prep
%autosetup -p1 -n %{srcname}-%{version}
sed -i requirements.txt \
  -e 's/==/>=/' -e 's/^\(pycryptodome\)/\1x/' \
  -e 's/\(bitarray.=2\.\)9/\18/'
sed -i setup.py -e 's/\(pycryptodome\)/\1x/' \
  -e 's/\(bitarray.=2\.\)9/\18/'


%build
%pyproject_wheel


%install
rm -rf $RPM_BUILD_ROOT
%pyproject_install
%pyproject_save_files '*' +auto


%check
#pytest

%files -n  python%{python3_pkgversion}-%{srcname} -f %{pyproject_files}


%changelog
* Sun Dec 06 2026 Martin RS - 0.3.1
- Update
* Sun May 05 2024 Martin RS - 0.1.15
- Update
* Sat Sep 03 2022 Martin RS - 0.1.12
- Initial
