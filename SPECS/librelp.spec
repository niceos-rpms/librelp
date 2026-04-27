Name:           librelp
Version:        1.12.0
Release:        1%{?dist}
Summary:        A library for reliable data transmission over network protocols
Summary(ru):    Библиотека для надежной передачи данных по сетевому протоколу
License:        GPL-3.0-or-later
URL:            http://www.librelp.com

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Source0:        http://download.rsyslog.com/librelp/%{name}-%{version}.tar.gz

BuildRequires:  autogen
BuildRequires:  gnutls-devel

Requires:       gnutls

%description
librelp provides a reliable transport for system logging over the RELP (Reliable Event Logging Protocol).
It is commonly used to transmit log messages between systems and applications with delivery guarantees,
including resilience to transient network failures.

%description -l ru
librelp предоставляет надёжный транспорт для системного логирования по протоколу RELP (Reliable Event Logging Protocol).
Библиотека используется для передачи лог-сообщений между системами и приложениями с гарантией доставки, включая
устойчивость к временным сетевым сбоям.

%package        devel
Summary:        Development files for the librelp library
Summary(ru):    Разработка библиотеки librelp
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel subpackage contains header files and development symlinks required
to build applications that use %{name}.

%description -l ru -n %{name}-devel
Подпакет %{name}-devel содержит файлы разработчика для библиотеки %{name}, включая заголовочные файлы,
а также библиотеки и ссылки для разработки. Необходим для сборки программ, использующих %{name}.

%prep
%autosetup
autoreconf -fiv

%build
%configure
%make_build

%install
%make_install %{?_smp_mflags}

%if 0%{?with_check}
%check
sed -i '/VALGRIND_TESTS= \\/d' tests/Makefile.am
sed -i '/duplicate-receiver-vg.sh \\/d' tests/Makefile.am
sed -i '/basic-sessionbreak-vg.sh/d' tests/Makefile.am

make check %{?_smp_mflags}
%endif

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root,-)
%{_libdir}/*.so.*

%files devel
%defattr(-,root,root,-)
%{_includedir}/*.h
%{_libdir}/*.a
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.12.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
