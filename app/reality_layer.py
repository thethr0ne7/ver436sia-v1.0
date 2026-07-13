from datetime import datetime, timezone
class RealityLayer:
    def __init__(self): self.events=[]
    def process_stream(self,stream):
        items=[] if stream is None else stream if isinstance(stream,list) else [stream]
        now=datetime.now(timezone.utc).isoformat()
        self.events.extend({'timestamp':now,'payload':x} for x in items)
        return {'status':'ok','events_added':len(items),'total_events':len(self.events)}
    def snapshot(self): return {'total_events':len(self.events),'last_event':self.events[-1] if self.events else None}
