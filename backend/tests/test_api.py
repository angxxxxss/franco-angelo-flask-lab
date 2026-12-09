import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import app as backend


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.client = backend.app.test_client()

    def test_profilo_saluto_e_404(self):
        self.assertEqual(self.client.get('/api/profilo').json['nome'], 'Angelo Franco')
        self.assertEqual(self.client.get('/api/saluto/Maria%20Rossi').json, {'messaggio': 'Ciao, Maria Rossi!'})
        self.assertEqual(self.client.get('/api/saluto/Maria%2FRossi').status_code, 200)
        self.assertEqual(self.client.get('/api/inesistente').status_code, 404)

    def test_cors_e_preflight(self):
        origin = 'http://localhost:4200'
        risposta = self.client.get('/api/profilo', headers={'Origin': origin})
        self.assertEqual(risposta.headers['Access-Control-Allow-Origin'], origin)
        risposta = self.client.options('/api/media', headers={
            'Origin': origin, 'Access-Control-Request-Method': 'POST',
            'Access-Control-Request-Headers': 'content-type',
        })
        self.assertIn('POST', risposta.headers['Access-Control-Allow-Methods'])
        self.assertEqual(risposta.headers['Access-Control-Allow-Origin'], origin)

    def test_csv(self):
        righe = self.client.get('/api/dati').json
        self.assertEqual(len(righe), 10)
        self.assertEqual(righe[0], {'citta': 'Roma', 'regione': 'Lazio', 'popolazione': 2748000})
        self.assertEqual([r['citta'] for r in righe if 'sic' in r['regione'].lower()], ['Palermo', 'Catania'])

    def test_csv_con_celle_vuote(self):
        with TemporaryDirectory() as cartella:
            file = Path(cartella) / 'dati.csv'
            file.write_text('citta,regione,popolazione\nRoma,,\n')
            with patch.object(backend, 'FILE_CSV', file):
                risposta = self.client.get('/api/dati')
                self.assertNotIn('NaN', risposta.text)
                self.assertEqual(risposta.json[0]['popolazione'], 0)

    def test_media(self):
        risposta = self.client.post('/api/media', json={'voti': [7, 8, 6.5]})
        self.assertEqual(risposta.status_code, 200)
        self.assertEqual(risposta.json, {'media': 7.17, 'quanti': 3})
        self.assertEqual(self.client.post('/api/media', json={'voti': [0]}).json['media'], 0)

    def test_media_non_valida(self):
        for corpo in [{}, {'voti': []}, {'voti': '7,8'}, {'voti': [True]},
                      {'voti': ['7']}, {'voti': [None]}, {'voti': [float('inf')]},
                      {'voti': [float('nan')]}, [], None]:
            with self.subTest(corpo=corpo):
                risposta = self.client.post('/api/media', json=corpo)
                self.assertEqual(risposta.status_code, 400)
                self.assertIn('errore', risposta.json)
        risposta = self.client.post('/api/media', data='{non-json', content_type='application/json')
        self.assertEqual(risposta.status_code, 400)


if __name__ == '__main__':
    unittest.main()
