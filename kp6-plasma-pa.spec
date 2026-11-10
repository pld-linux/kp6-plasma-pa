#
# Conditional build:
%bcond_with	tests		# build with tests
%define		kdeplasmaver	6.8.3
%define		qtver		5.15.2
%define		kpname		plasma-pa

Summary:	KDE Plasma Pulse Audio
Name:		kp6-%{kpname}
Version:	6.8.3
Release:	1
License:	LGPL v2.1+
Group:		X11/Libraries
Source0:	https://download.kde.org/stable/plasma/%{kdeplasmaver}/%{kpname}-%{version}.tar.xz
# Source0-md5:	d2fa7f4983315c30cbdb735b15ac72c6
URL:		http://www.kde.org/
BuildRequires:	Qt6Core-devel >= %{qtver}
BuildRequires:	cmake >= 3.16.0
BuildRequires:	fontconfig-devel
BuildRequires:	kf6-attica-devel
BuildRequires:	kf6-kauth-devel
BuildRequires:	kf6-kcmutils-devel
BuildRequires:	kf6-kdbusaddons-devel
BuildRequires:	kf6-kdeclarative-devel
BuildRequires:	kf6-kdoctools-devel
BuildRequires:	kf6-kglobalaccel-devel
BuildRequires:	kf6-ki18n-devel
BuildRequires:	kf6-knewstuff-devel
BuildRequires:	kf6-knotifications-devel
BuildRequires:	kf6-knotifyconfig-devel
BuildRequires:	kf6-kpeople-devel
BuildRequires:	kf6-krunner-devel
BuildRequires:	kf6-kwallet-devel
BuildRequires:	kf6-pulseaudio-qt-devel >= 1.6.0
BuildRequires:	kp6-libplasma-devel >= %{version}
BuildRequires:	kp6-plasma-activities-stats-devel
BuildRequires:	ninja
BuildRequires:	pulseaudio-devel
BuildRequires:	rpmbuild(macros) >= 1.164
BuildRequires:	xorg-driver-input-evdev-devel
BuildRequires:	xorg-driver-input-synaptics-devel
BuildRequires:	xorg-lib-libXft-devel
BuildRequires:	xz
Suggests:	perl-base
Requires(post,postun):	desktop-file-utils
%requires_eq_to Qt6Core Qt6Core-devel
Obsoletes:	kp5-%{kpname} < 6
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		qt6dir		%{_libdir}/qt6

%description
Plasma applet for audio volume management using PulseAudio.

%description -l pl.UTF-8
Aplet Plazmy do zarządzania głośnością dźwięku przy użyciu PulseAudio.

%prep
%setup -q -n %{kpname}-%{version}

%build
%cmake -B build \
	-G Ninja \
	%{!?with_tests:-DBUILD_TESTING=OFF} \
	-DKDE_INSTALL_USE_QT_SYS_PATHS=ON \
	-DKDE_INSTALL_DOCBUNDLEDIR=%{_kdedocdir}
%ninja_build -C build

%if %{with tests}
ctest
%endif

%install
rm -rf $RPM_BUILD_ROOT
%ninja_install -C build

%find_lang %{kpname} --all-name --with-kde

%clean
rm -rf $RPM_BUILD_ROOT

%post
/sbin/ldconfig
%update_desktop_database_post

%postun
/sbin/ldconfig
%update_desktop_database_postun

%files -f %{kpname}.lang
%defattr(644,root,root,755)
%dir %{_libdir}/qt6/qml/org/kde/plasma/private/volume
%{_libdir}/qt6/qml/org/kde/plasma/private/volume/kde-qmlmodule.version
%{_libdir}/qt6/qml/org/kde/plasma/private/volume/plasma-volume-declarative.qmltypes
%{_libdir}/qt6/qml/org/kde/plasma/private/volume/PulseObjectFilterModel.qml
%{_libdir}/qt6/plugins/plasma/applets/org.kde.plasma.volume.so
%{_libdir}/qt6/qml/org/kde/plasma/private/volume/libplasma-volume-declarative.so
%{_libdir}/qt6/qml/org/kde/plasma/private/volume/qmldir
%{_libdir}/qt6/plugins/plasma/kcms/systemsettings/kcm_pulseaudio.so
%{_desktopdir}/kcm_pulseaudio.desktop
%ghost %{_libdir}/libplasma-volume.so.6
%{_libdir}/libplasma-volume.so.*.*
%{_libdir}/qt6/plugins/kf6/kded/audioshortcutsservice.so
%{_datadir}/qlogging-categories6/plasmapa.categories
%{_datadir}/config.kcfg/plasmapa.kcfg
