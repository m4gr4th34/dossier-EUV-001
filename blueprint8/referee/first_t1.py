import sys,time,math
sys.path.insert(0,'/tmp/ref8/repo/blueprint8')
import budget8 as B
L13=B.L13
with B.machine(B.RATING8,B.DOSE8,B.FIELDS8,B.FIELD8,B.CHAIN8,B.EOL8,80.0):
    Sh=L13.share(L13.CHAIN); print('share',Sh, 'step',L13.step(), 'scan',L13.scan_len())
    # what wph does the model give at the maker's 175, with chapter's costs and no lot readings
    for src in (600,1000,4690):
        ce=src*Sh*B.EOL8; cf=src*Sh
        print(src, 'wph fresh', L13.wph(cf, L13.READ[0]+L13.PLATE+L13.CAL, dose=L13.DOSE), 'wph fresh no costs', L13.wph(cf,0.0,dose=L13.DOSE))
    # wafer watts for 175 wph with no readings
    print('watts for 175 no costs', L13.watts(0.0,target=175.0,dose=500.0))
    print('time budget 175:',3600/175, 'steps',192*L13.step(),'exch',L13.EXCH)
with B.machine(185.0,200.0,B.FIELDS8,B.FIELD8,B.CHAIN8,B.EOL8,80.0):
    print('watts for 185wph @20mJ no costs', L13.watts(0.0,target=185.0,dose=200.0))
