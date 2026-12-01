%define sover 42
%define libname %mklibname vips %{sover}
%define devname %mklibname vips -d

Name:		libvips
Version:	8.19.0
Release:	1
Summary:	Demand-driven image processing library
Group:		System/Libraries
License:	LGPL-2.1-or-later AND MIT
URL:		https://www.libvips.org/
Source0:	https://github.com/libvips/libvips/releases/download/v%{version}/vips-%{version}.tar.xz

BuildSystem:	meson
BuildOption:	-Ddefault_library=shared
BuildOption:	-Dexamples=false
BuildOption:	-Ddocs=false
BuildOption:	-Dcpp-docs=false
BuildOption:	-Dvapi=false
BuildOption:	-Dfuzz=false
BuildOption:	-Ddeprecated=false
BuildOption:	-Dintrospection=disabled
# ImageMagick, PDFium and OpenSlide are not in the cooker repositories.
# ImageMagick and PDFium duplicate loaders we already get from libjpeg,
# libpng, libheif, libjxl and poppler. OpenSlide is only for whole-slide
# microscopy images.
BuildOption:	-Dmagick=disabled
BuildOption:	-Dpdfium=disabled
BuildOption:	-Dnifti=disabled
BuildOption:	-Duhdr=disabled
BuildOption:	-Dspng=disabled
BuildOption:	-Djpeg=enabled
BuildOption:	-Dpng=enabled
BuildOption:	-Dwebp=enabled
BuildOption:	-Dtiff=enabled
BuildOption:	-Dexif=enabled
BuildOption:	-Dlcms=enabled
BuildOption:	-Dfftw=enabled
BuildOption:	-Dorc=enabled
BuildOption:	-Dfontconfig=enabled
BuildOption:	-Dheif=enabled
BuildOption:	-Djpeg-xl=enabled
BuildOption:	-Dpangocairo=enabled
BuildOption:	-Dpoppler=enabled
BuildOption:	-Dopenexr=enabled
BuildOption:	-Dopenjpeg=enabled
BuildOption:	-Dhighway=enabled
BuildOption:	-Draw=enabled
BuildOption:	-Drsvg=enabled
BuildOption:	-Darchive=enabled
BuildOption:	-Dcfitsio=enabled
BuildOption:	-Dmatio=enabled
BuildOption:	-Dimagequant=enabled
BuildOption:	-Dzlib=enabled
BuildOption:	-Dcgif=enabled
BuildOption:	-Dopenslide=disabled

BuildRequires:	gettext
BuildRequires:	pkgconfig(glib-2.0) >= 2.52
BuildRequires:	pkgconfig(gobject-2.0)
BuildRequires:	pkgconfig(gio-2.0)
BuildRequires:	pkgconfig(gmodule-no-export-2.0)
BuildRequires:	pkgconfig(expat)
BuildRequires:	pkgconfig(libjpeg)
BuildRequires:	pkgconfig(libpng)
BuildRequires:	pkgconfig(libwebp)
BuildRequires:	pkgconfig(libwebpmux)
BuildRequires:	pkgconfig(libtiff-4)
BuildRequires:	pkgconfig(libexif)
BuildRequires:	pkgconfig(lcms2)
BuildRequires:	pkgconfig(fftw3)
BuildRequires:	pkgconfig(orc-0.4)
BuildRequires:	pkgconfig(fontconfig)
BuildRequires:	pkgconfig(libheif)
BuildRequires:	pkgconfig(libjxl)
BuildRequires:	pkgconfig(libjxl_threads)
BuildRequires:	pkgconfig(pangocairo)
BuildRequires:	pkgconfig(librsvg-2.0)
BuildRequires:	pkgconfig(poppler-glib)
BuildRequires:	pkgconfig(OpenEXR)
BuildRequires:	pkgconfig(libopenjp2)
BuildRequires:	pkgconfig(libhwy)
BuildRequires:	pkgconfig(libraw)
BuildRequires:	pkgconfig(cfitsio)
BuildRequires:	pkgconfig(matio)
# matio.pc links with -lhdf5 and does not require the hdf5 development files.
BuildRequires:	hdf5-devel
BuildRequires:	pkgconfig(libarchive)
BuildRequires:	pkgconfig(zlib)
BuildRequires:	pkgconfig(cgif)
BuildRequires:	pkgconfig(imagequant)

%description
libvips is a demand-driven, threaded image processing library.
Node applications use it through sharp to resize images.

Format support comes from the system image libraries named in the
build requirements. A private copy of those libraries is not shipped.

%package -n %{libname}
Summary:	Shared library for libvips
Group:		System/Libraries

%description -n %{libname}
Shared libvips library and its format modules.

%package -n %{devname}
Summary:	Development files for libvips
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	vips-devel = %{EVRD}
Provides:	%{name}-devel = %{EVRD}

%description -n %{devname}
Headers and the vips pkgconfig file for building software against libvips.

%prep
%autosetup -p1 -n vips-%{version}

%install -a
%find_lang vips8.19

%check
%meson_test

%files -f vips8.19.lang
%license LICENSE
%license libvips/foreign/libnsgif/COPYING
%doc README.md
%{_bindir}/vips
%{_bindir}/vipsedit
%{_bindir}/vipsheader
%{_bindir}/vipsthumbnail
%{_mandir}/man1/vips.1*
%{_mandir}/man1/vipsedit.1*
%{_mandir}/man1/vipsheader.1*
%{_mandir}/man1/vipsthumbnail.1*

%files -n %{libname}
%{_libdir}/libvips.so.%{sover}*
%{_libdir}/libvips-cpp.so.%{sover}*
# Meson installs modules under vips-modules-MAJOR.MINOR.
%{_libdir}/vips-modules-8.19/

%files -n %{devname}
%{_includedir}/vips/
%{_libdir}/libvips.so
%{_libdir}/libvips-cpp.so
%{_libdir}/pkgconfig/vips.pc
%{_libdir}/pkgconfig/vips-cpp.pc
