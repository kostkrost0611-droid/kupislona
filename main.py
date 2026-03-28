from flask import Flask, request, jsonify
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

sessionStorage = {}

def main():
    logging.info(f'Request: {request.json!r}')

    response = {
        'session': request.json['session'],
        'version': request.json['version'],
        'response': {
            'end_session': False
        }
    }

    handle_dialog(request.json, response)

    logging.info(request.json, response)

    return jsonify(response)

def handle_dialog(req, res):
    user_id = req['session']['user_id']
    if req['session']['new']:
        sessionStorage[user_id] = {
            'suggest': [
                'Не хочу!'
                'Не буду!'
                'Отстань!'
            ]
        }
        res['responce']['text'] = 'Привет, купи слона!'
        res['responce']['buttons'] = get_suggest(user_id)
        return

    if req['request']['original'].lower() in [
        'ок',
        'хорошо',
        'ладно',
        'покупаю',
    ]:

        res['responce']['text'] = 'Слона можно найти на яндекс маркете!'
        res['responce']['end_session'] = True
        return

    res['response']['text'] = \
        f"{req['response']['original_utterance']}, а ты купи слона"
    res['response']['buttons'] = get_suggest(user_id)



def get_suggest(user_id):
    session = sessionStorage[user_id]
    suggests = [
        {'title': suggest, 'hide': True}
        for suggest in session['suggest'][:2]
    ]

    session['suggests'] = session['suggests'][:1]
    sessionStorage[user_id] = session
    if len(suggests) < 2:
        suggests.append({
            "title": "ладно",
            "url": 'https://market.yandex.ru/category/slony?ysclid=mna4qdq9al582552566&wprid=1774690211807994-11885130300853711783-balancer-l7leveler-kubr-yp-sas-191-BAL&utm_source_service=web&clid=703&src_pof=703&icookie=%252ByBJtUUz1%252FPdz6N9Q%252FLzdfo7TL0w3fHWOg0LoZVChyZvxdEe44MpFTAhyXzCezGgmGW94tsvVV1BscmwRtfk412ZFYw%253D&baobab_event_id=mna4qdq9al',
            "hide" : True
        })
    return suggests


#if __name__ == '__main__':
    #pass
