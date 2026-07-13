from app.rules import analyze_text
from app.reality_layer import RealityLayer
class Ver436SIAOrchestrator:
    def __init__(self,reality=None): self.reality=reality or RealityLayer()
    def run(self,text):
        fragments,cards,summary=analyze_text(text)
        self.reality.process_stream({'type':'analysis_request','text':text,'summary':summary})
        summary={**summary,'runtime_state':self.reality.snapshot()}
        return {'fragments':[x.model_dump() for x in fragments],'decision_cards':[x.model_dump() for x in cards],'summary':summary}
