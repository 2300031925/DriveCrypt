import time,csv,json
from app import DriveCryptApp
from intelligence.classifier import classify_message
from intelligence.weighted_selector import WeightedCryptoSelector

def evaluate(strategy,cycles=10):
    engine=DriveCryptApp(total_vehicles=5);selector=WeightedCryptoSelector();rows=[];switches=0;start=time.perf_counter()
    for cycle in range(cycles):
        threat='LOW' if cycle%2==0 else 'HIGH'
        for raw in engine.simulator.generate_messages():
            item=classify_message(raw);decision=selector.select_algorithm(item,threat_level=threat);candidate=decision['selected_algorithm']
            if strategy=='Fixed AES': algorithm='AES-256-GCM'
            elif strategy=='Weighted only': algorithm=candidate
            else:
                change=engine.switcher.choose(item['vehicle_id'],decision);algorithm=change['algorithm'];switches+=int(change['switched'])
            key=engine.keys.get_key(item['vehicle_id']);aad=json.dumps({'vehicle_id':item['vehicle_id'],'message_id':item['message_id'],'algorithm':algorithm},sort_keys=True).encode();plain=json.dumps(item,sort_keys=True).encode();encrypted=engine.receiver.engine.encrypt(plain,key,algorithm,aad) if hasattr(engine.receiver,'engine') else None
            if encrypted is None:
                from security.encryption import CryptoEngine
                encrypted=CryptoEngine.encrypt(plain,key,algorithm,aad)
            recovered=engine.receiver.receive(item['vehicle_id'],encrypted,aad)
            if recovered!=plain: raise RuntimeError('Integrity validation failed')
            rows.append(algorithm)
    elapsed=time.perf_counter()-start;return [strategy,len(rows),round(elapsed,6),round(len(rows)/elapsed,2),round(elapsed*1000/len(rows),4),switches, 'PASSED'],rows

results=[]
for strategy in ['Fixed AES','Weighted only','Weighted + dynamic switching']:
    result,algorithms=evaluate(strategy);results.append(result);print(result)
with open('security_strategy_comparison.csv','w',newline='',encoding='utf-8') as f:
    w=csv.writer(f);w.writerow(['Strategy','Messages','Elapsed_seconds','Throughput_msg_sec','Latency_ms','Switches','Integrity']);w.writerows(results)
print('Saved security_strategy_comparison.csv')
