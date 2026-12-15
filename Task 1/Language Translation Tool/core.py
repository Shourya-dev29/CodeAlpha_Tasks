import html, os, uuid
import requests
LANGS={'en','hi','es','fr','de','ja','bn','ta','ar'}
SAMPLE={('en','hi','Hello, how are you?'):'नमस्ते, आप कैसे हैं?',('en','es','Hello, how are you?'):'Hola, ¿cómo estás?',('en','fr','Hello, how are you?'):'Bonjour, comment allez-vous ?'}
def handle(data):
    text=data['text'].strip(); source=data['source']; target=data['target']; provider=data.get('provider','mymemory')
    if source not in LANGS or target not in LANGS: raise ValueError('Unsupported language')
    if not text or len(text.encode('utf-8'))>500: raise ValueError('Enter 1–500 UTF-8 bytes.')
    if source==target: return {'translation':text,'provider':'Same language (no API)'}
    if provider=='demo':
        result=SAMPLE.get((source,target,text))
        if result is None: raise ValueError('Offline demo supports only the displayed sample in Hindi, Spanish or French.')
        return {'translation':result,'provider':'Offline sample — not API output'}
    if provider=='azure':
        key=os.environ.get('AZURE_TRANSLATOR_KEY'); region=os.environ.get('AZURE_TRANSLATOR_REGION')
        if not key: raise ValueError('Set AZURE_TRANSLATOR_KEY first.')
        headers={'Ocp-Apim-Subscription-Key':key,'Content-Type':'application/json','X-ClientTraceId':str(uuid.uuid4())}
        if region: headers['Ocp-Apim-Subscription-Region']=region
        r=requests.post('https://api.cognitive.microsofttranslator.com/translate',params={'api-version':'3.0','from':source,'to':target},headers=headers,json=[{'Text':text}],timeout=20)
        r.raise_for_status(); return {'translation':r.json()[0]['translations'][0]['text'],'provider':'Microsoft Translator'}
    if provider!='mymemory': raise ValueError('Unknown provider')
    r=requests.get('https://api.mymemory.translated.net/get',params={'q':text,'langpair':f'{source}|{target}'},timeout=20); r.raise_for_status(); payload=r.json()
    if str(payload.get('responseStatus'))!='200' or not payload.get('responseData',{}).get('translatedText'): raise ValueError('Translation API rejected the request or quota is exhausted.')
    return {'translation':html.unescape(payload['responseData']['translatedText']),'provider':'MyMemory API'}
