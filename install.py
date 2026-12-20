"""Marvel Heroes Omega 1.52, offline Simplified Chinese installer."""
from pathlib import Path
from hashlib import sha256
import json, os, re, struct, sys, tempfile, zipfile
from struct import pack, unpack_from

BASE = Path(__file__).resolve().parent
FONT = 'UnrealEngine3/MarvelGame/CookedPCConsole/MarvelFonts_SF.upk'
OLD = '43b7f8576a487601e812607e1c18f3ced659629de22b0cf7c7ae97b601adf76e'
NEW = '11a8be30b998e8d7487afd729de6f88caefe3676c5a87aa27b184f5d0ca8efca'
PACKAGE = '1290dcf4a6ee3e3be2c76936fd2904357e77414cd350caa77b36d8a5b4f6b6c2'
def digest(data):
    return sha256(data).hexdigest()

def check(ok, msg):
    if not ok:
        raise ValueError(msg)

def build(orig, archive):
    import lzokay
    b=bytearray()
    for x in range(7):
        u,n,o,l=unpack_from('<4I',orig,117+16*x)
        k=(n+131071)//131072
        z=o+16+8*k
        for r in range(k):
            a,c=unpack_from('<II',orig,o+16+8*r)
            b.extend(lzokay.decompress(orig[z:z+a],c))
            z+=a
    for title in (b'Noto Sans TC Bold',b'Noto Sans TC Medium'):
        j=b.index(title)+len(title)+3
        count=unpack_from('<H',b,j-2)[0]
        offsets=unpack_from('<%dI'%(count+1),b,j)
        k=j+offsets[-1]
        codes=b[k:k+2*count].decode('utf-16le')
        drop,add=json.loads(archive.read(title.decode()+'.json'))
        q=k+4*count+6
        items={}
        for idx,ch in enumerate(codes):
            z=(5+4*(b[q]>>3)+7)//8
            adv=k+2*count+6+idx*2
            items[ch]=(b[j+offsets[idx]:j+offsets[idx+1]],b[adv:adv+2],b[q:q+z])
            q+=z
        for x in drop:
            del items[x]
        for x,v in add.items():
            items[x]=(bytes.fromhex(v),*items['中'][1:])
        order=sorted(items)
        data=bytearray()
        pos=[]
        for x in order:
            pos.append(offsets[0]+len(data))
            data.extend(items[x][0])
        block=(pack('<%dI'%(count+1),*pos,offsets[-1])+data+''.join(order).encode('utf-16le')
               +b[k+2*count:k+2*count+6]+b''.join(items[x][1] for x in order)+b''.join(items[x][2] for x in order))
        check(len(block)==q-j,'字体长度不匹配')
        b[j:q]=block
    out=bytearray(orig[:441])
    for x in range(7):
        p=117+16*x
        u,n,o,l=unpack_from('<4I',orig,p)
        chunk=orig[o:o+l]
        if x==1:
            raw=b[u-329:u-329+n]
            parts=[]
            meta=bytearray()
            for a in range(0,n,131072):
                v=bytes(raw[a:a+131072])
                c=lzokay.compress(v)
                parts.append(c)
                meta.extend(pack('<II',len(c),len(v)))
            chunk=pack('<4I',0x9e2a83c1,131072,sum(map(len,parts)),n)+meta+b''.join(parts)
        struct.pack_into('<II',out,p+8,len(out),len(chunk))
        out.extend(chunk)
    check(digest(out)==NEW,'生成字体校验失败，请核对 lzokay 版本')
    return bytes(out)

def write(path,data):
    if data is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(data)
    t=Path(f.name)
    try:
        os.replace(t,path)
    finally:
        t.unlink(missing_ok=True)

def read(p):
    return p.read_bytes() if p.exists() else None

def main(root,cfg,restore):
    paths={FONT:root/FONT}
    for n in ['chi.all.locale']+['chi.all/chi.all_'+h+'F'*15+'.string' for h in '37BF']:
        paths[n]=root/'Data/Game/Loco'/n
    for n in ['Engine.CHI','Subtitles.chi']:
        paths[n]=root/'UnrealEngine3/MarvelGame/Localization/CHI'/n
    for n in ['MarvelEngine.ini','MarvelGame.ini']:
        paths[n]=cfg/n
    bak=root/'MHO-ZH-backup-v01'
    manifest=bak/'files.json'
    before={k:read(p) for k,p in paths.items()}
    after={}
    if restore:
        meta=json.loads(manifest.read_text('utf8'))
        for k,p in paths.items():
            old,new=meta[k]
            data=None if old is None else (bak/p.name).read_bytes()
            check(data is None or digest(data)==old,'备份校验失败 '+p.name)
            if before[k]!=data and not k.endswith('.ini'):
                check(before[k] is not None and digest(before[k])==new,'安装后文件发生变化 '+p.name)
            after[k]=data
    else:
        check(not bak.exists(),'已有备份，请先查看 README')
        check(digest(before[FONT] or b'')==OLD,'需要 1.52 原版字体，请核对游戏目录和版本')
        package=BASE/'zh-CN.zip'
        check(digest(package.read_bytes())==PACKAGE,'语言包损坏')
        with zipfile.ZipFile(package) as z:
            after[FONT]=build(before[FONT],z)
            for k,p in paths.items():
                if k==FONT: continue
                if not k.endswith('.ini'):
                    after[k]=z.read(p.name)
                    continue
                data=before[k]
                check(data is not None,'请先运行游戏一次再退出，未找到 '+str(p))
                options=[(b'Language',b'CHI'),(b'bSubtitlesEnabled',b'True')] if k=='MarvelEngine.ini' else [(b'LocaleDirectory',b'chi.all')]
                for key,v in options:
                    data,num=re.subn(rb'(?mi)^'+key+rb'=[^\r\n]*',key+b'='+v,data,count=1)
                    check(num==1,'缺少设置项 '+key.decode())
                after[k]=data
        bak.mkdir()
        meta={}
        for k,p in paths.items():
            data=before[k]
            if data is not None: write(bak/p.name,data)
            meta[k]=[None if data is None else digest(data),digest(after[k])]
        write(manifest,json.dumps(meta,indent=2).encode())
    changed=[]
    try:
        for k,p in paths.items():
            if before[k]==after[k]:continue
            write(p,after[k])
            changed.append(k)
            check(read(p)==after[k],'回读失败 '+p.name)
    except BaseException:
        for k in reversed(changed):write(paths[k],before[k])
        raise
    print('已恢复原文件，备份仍保留。' if restore else '安装成功。备份位于 '+str(bak))

if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('game',type=Path)
    ap.add_argument('--restore',action='store_true')
    ap.add_argument('--config',type=Path)
    a=ap.parse_args()
    if os.name=='nt':
        import ctypes,subprocess
        buf=ctypes.create_unicode_buffer(1024)
        check(ctypes.windll.shell32.SHGetFolderPathW(None,5,None,0,buf)==0,'无法定位文档目录')
        docs=Path(buf.value)
        check(b'marvelheroesomega.exe' not in subprocess.check_output(['tasklist','/FO','CSV','/NH']).lower(),'请先退出游戏')
    else:docs=Path.home()/'Documents'
    main(a.game.resolve(),a.config or docs/'My Games/Marvel Heroes/MarvelGame/Config',a.restore)

