%global forgeurl https://github.com/Ashus/streamripper
%global tag      v%{version}

Summary: Shoutcast and icecast compatible streams recorder
Name:    streamripper
Version: 1.68.3
Release: %{autorelease}
%{forgemeta}
License: GPL-2.0-or-later
URL:     %{forgeurl}
Source0: %{forgesource}

BuildSystem:    cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  faad2-devel
BuildRequires:  glib2-devel >= 2.16
BuildRequires:  libogg-devel
BuildRequires:  libvorbis-devel
BuildRequires:  libmad-devel
BuildRequires:  openssl-devel

%description

Streamripper records shoutcast and icecast compatible streams, in their
native format. The following formats are supported: mp3, nsv, aac, and
ogg. The meta data within the stream are interpreted to determine the
beginning and end of each song, and stores the songs on your hard  disk
as individual files. In addition, streamripper includes a relay server
for listening to the station while you are recording.

%prep
%forgeautosetup -p1
sed -i 's|DESTINATION lib)|DESTINATION lib${LIB_SUFFIX})|' lib/CMakeLists.txt

%files
%doc README THANKS *.txt CHANGES
%license COPYING
%{_bindir}/streamripper
%{_libdir}/libstreamripper1.so

%changelog
%autochangelog