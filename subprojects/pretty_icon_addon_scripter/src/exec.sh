#!/bin/sh
_here=$(pwd)
_dev=
_bf=
while read -r _d _m _rest; do
  [ "$_m" = "$_here" ] && { _dev=$_d; break; }
done < /proc/mounts 2>/dev/null
case "$_dev" in
  /dev/loop*)
    read -r _bf < "/sys/block/${_dev#/dev/}/loop/backing_file" 2>/dev/null
    _bf=${_bf% (deleted)}
    case "$_bf" in *.uce) ;; *) _bf= ;; esac
    ;;
esac
if [ -z "$_bf" ]; then
  for _usb in /media/usb0 /media/usb1 /media/usb2 "$HOME"; do
    [ -d "$_usb/OneSauce/Launch One saUCE" ] && { _bf="$_usb/OneSauce/Launch One saUCE.uce"; break; }
    [ -d "$_usb/OneSauce/scripter" ] && { _bf="$_usb/OneSauce/scripter.uce"; break; }
  done
fi
[ -n "$_bf" ] && export UCE_FULL_PATH="$_bf"

/emulator/retroplayer ./emu/core.so "./roms/rom.bin"
