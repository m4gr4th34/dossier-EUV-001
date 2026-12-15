import sys,time,math,inspect
sys.path.insert(0,'/tmp/ref8/repo/blueprint8')
import budget8 as B
src_code=inspect.getsource(B.loop).replace("range(12)","range(1)").replace("def loop(","def loop1(")
exec(src_code, B.__dict__)
hq=float(sys.argv[1]); acc=float(sys.argv[2])
with B.machine(B.RATING8,B.DOSE8,B.FIELDS8,B.FIELD8,B.CHAIN8,B.EOL8,acc):
    for s in [float(x) for x in sys.argv[3:]]:
        t=time.time(); c=B.loop1(B.ONE8,B.M8,s,heat_q=hq); h=c['hist'][0]
        print(hq,acc,s,'->',h['source_next_W'],h['reason'],'core',h['heat_core_nm'],'allot',h['scale_row_allotted_nm'],'n',h['readings_reading_row'],h['readings_scale_row'],'share',h['share'],round(time.time()-t),'s',flush=True)
