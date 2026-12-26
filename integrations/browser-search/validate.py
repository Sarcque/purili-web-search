import json, pathlib, urllib.parse, zipfile
from PIL import Image
root=pathlib.Path(__file__).parent
for browser in ('firefox','chrome'):
    folder=root/browser
    manifest=json.loads((folder/'manifest.json').read_text())
    assert manifest['manifest_version']==3
    assert set(manifest['chrome_settings_overrides'])=={'search_provider'}
    provider=manifest['chrome_settings_overrides']['search_provider']
    assert provider['is_default'] is False
    assert not any(key in manifest for key in ('background','host_permissions','permissions','content_scripts','chrome_url_overrides'))
    url=urllib.parse.urlparse(provider['search_url'].replace('{searchTerms}',urllib.parse.quote('maps & roads')))
    assert (url.scheme,url.netloc,url.path)==('https','puri.li','/search')
    assert urllib.parse.parse_qs(url.query)=={'q':['maps & roads']}
    for size, name in manifest['icons'].items():
        assert Image.open(folder/name).size==(int(size),int(size))
    if browser=='firefox':
        assert (folder/provider['favicon_url']).is_file()
        assert manifest['browser_specific_settings']['gecko']['data_collection_permissions']['required']==['searchTerms']
    with zipfile.ZipFile(root/'dist'/f'purili-{browser}.zip','w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(folder.iterdir()):z.write(p,p.name)
    with zipfile.ZipFile(root/'dist'/f'purili-{browser}.zip') as z:
        assert z.testzip() is None
        assert json.loads(z.read('manifest.json'))==manifest
    print(browser,'manifest, opt-in, escaping, icons and package checks passed')
