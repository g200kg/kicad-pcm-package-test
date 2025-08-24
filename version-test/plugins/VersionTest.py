import wx
from kipy import KiCad

if __name__ == '__main__':
    app = wx.App(False)
    kicad = KiCad()
    try:
        dlg = wx.MessageDialog(None, f'KiCad version: {kicad.get_version().full_version}\nAPI Version: {kicad.get_api_version()}', 'VersionTest')
    except BaseException as e:
        dlg = wx.MessageDialog(None, f'Not connected to KiCad: {e}', 'VersionTest', wx.ICON_ERROR)
    dlg.ShowModal()
    dlg.Destroy()

