"""Üç algoritmanın çalışan simülasyon çıktısını SVG dosyası olarak oluşturur."""
from html import escape
from pathlib import Path
from app import run_all

PROCESSES = [{'arrival': a, 'burst': b} for a, b in [(0,5),(1,3),(2,8),(3,6)]]
QUANTUM = 2
COLORS = {'P1':'#2869ad','P2':'#188878','P3':'#b85e22','P4':'#7659a8','Boş':'#91a1ad'}

def export():
    results = run_all(PROCESSES, QUANTUM)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1250" height="520" viewBox="0 0 1250 520">']
    def rect(x,y,w,h,fill,rx=0):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"/>')
    def text(x,y,value,size=20,color='#172739',weight='normal',anchor='start'):
        svg.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')
    def fmt(n): return f'{n:.2f}'.replace('.',',')
    rect(0,0,1250,520,'#f2f5f9')
    rect(0,0,1250,76,'#172f4b')
    text(27,33,'CPU Çizelgeleme Simülasyonu',27,'#ffffff','bold')
    text(28,59,'UYB207 — çalıştırılan örnek süreçlerin karşılaştırması',17,'#d1e3f5')
    rect(22,92,320,402,'#ffffff',10)
    rect(357,92,870,402,'#ffffff',10)
    text(40,124,'Süreç girdileri',21,weight='bold')
    text(40,160,'Süreç',15,'#537087','bold');text(145,160,'Geliş',15,'#537087','bold');text(240,160,'CPU',15,'#537087','bold')
    for i,p in enumerate(PROCESSES):
        y=193+i*38
        rect(39,y-18,13,13,COLORS[f'P{i+1}'],3)
        text(62,y,f'P{i+1}',18,weight='bold');text(166,y,p['arrival'],18);text(252,y,p['burst'],18)
        rect(40,y+10,284,1,'#e3e9ef')
    text(40,372,f'Round Robin kuantumu: {QUANTUM}',17,weight='bold')
    text(40,410,'Süre: zaman birimi',15,'#537087')
    text(40,438,'Bağlam değiştirme maliyeti: 0',15,'#537087')
    text(378,125,'Algoritma sonuçları ve Gantt şeması',21,weight='bold')
    for x,label in [(378,'Algoritma'),(595,'Ort. bekleme'),(823,'Ort. dönüş'),(1065,'Ort. yanıt')]:text(x,157,label,15,'#537087','bold')
    for i,r in enumerate(results):
        yy=184+i*31
        if r['algorithm']=='SJF': rect(370,yy-20,841,29,'#e4f3e9',3)
        text(379,yy,r['algorithm'] if r['algorithm']!='RR' else 'Round Robin',17,weight='bold')
        for x,key in [(630,'waiting'),(853,'turnaround'),(1093,'response')]:text(x,yy,fmt(r['averages'][key]),18,weight='bold')
    max_duration=max(r['duration'] for r in results);start=485;width=722
    for i,r in enumerate(results):
        y=282+i*60
        text(378,y+22,r['algorithm'] if r['algorithm']!='RR' else 'RR',17,weight='bold')
        for s in r['timeline']:
            xx=start+s['start']/max_duration*width; w=(s['end']-s['start'])/max_duration*width
            rect(round(xx,2),y,round(w-.7,2),31,COLORS[s['id']],2)
            text(xx+w/2,y+21,s['id'],13,'white','bold','middle')
        for j in sorted({s['start'] for s in r['timeline']} | {r['duration']}):
            text(start+j/max_duration*width,y+47,j,12,'#53677a',anchor='middle')
    waiting=min(results,key=lambda r:r['averages']['waiting']); response=min(results,key=lambda r:r['averages']['response'])
    label=lambda r: 'Round Robin' if r['algorithm']=='RR' else r['algorithm']
    text(378,480,f"En düşük ort. bekleme: {label(waiting)} ({fmt(waiting['averages']['waiting'])})   •   En düşük ort. yanıt: {label(response)} ({fmt(response['averages']['response'])})",15,'#315c47','bold')
    svg.append('</svg>')
    path=Path('simulasyon_ciktisi.svg');path.write_text('\n'.join(svg),encoding='utf-8');print(f'Çıktı kaydedildi: {path.resolve()}')

if __name__=='__main__': export()
