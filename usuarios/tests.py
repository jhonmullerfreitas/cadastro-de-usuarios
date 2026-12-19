from django.test import TestCase
from rest_framework.test import APITestCase
from .models import Usuario
from django.core.exceptions import ValidationError
from datetime import date

class TesteUsuario(TestCase):
    def test_criar_usuario_com_model(self):
        usuario = Usuario.objects.create(
            nome="Fulano",
            email="fulano@gmail.com",
            nascimento="2000-01-01"
        )

        with self.assertRaises(ValidationError):
            usuario.full_clean()

        nascimento_esperado = date.fromisoformat("2000-01-01")
        self.assertEqual(usuario.nome, "Fulano")
        self.assertEqual(usuario.email, "fulano@gmail.com")
        self.assertEqual(usuario.nascimento, nascimento_esperado)
        self.assertEqual(Usuario.objects.count(), 1)

class TesteRota(APITestCase):
    def test_rota_post_usuario_sem_campos_obrigatorios(self):
        dados = {}
        response = self.client.post(
            '/api/usuarios/',
            dados,
            format='json'
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn('nome', response.data)
        self.assertEqual(response.data['nome'][0], 'Este campo é obrigatório.')
        self.assertIn('cpf', response.data)
        self.assertEqual(response.data['cpf'][0], 'Este campo é obrigatório.')
        self.assertIn('email', response.data)
        self.assertEqual(response.data['email'][0], 'Este campo é obrigatório.')
        self.assertIn('nascimento', response.data)
        self.assertEqual(response.data['nascimento'][0], 'Este campo é obrigatório.')

    def test_rota_get_um_usuario(self):
        Usuario.objects.create(
            nome="Fulano",
            email="fulano@gmail.com",
            cpf="00000000000",
            nascimento="2000-01-01"
        )

        response = self.client.get('/api/usuarios/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['nome'], "Fulano")
        self.assertEqual(response.data[0]['cpf'], "00000000000")
        self.assertIn('criado_em', response.data[0])
        self.assertIn('atualizado_em', response.data[0])

    def test_rota_get_tres_usuarios(self):
        usuarios = []
        for n in range(1,4):
            Usuario.objects.create(
                nome=f"Fulano{n}",
                email=f"fulano{n}@gmail.com",
                cpf=f"0220000000{n}",
                nascimento=f"2000-01-0{n}"
            )

            dados = {
                "nome": f"Fulano{n}",
                "email": f"fulano{n}@gmail.com",
                "cpf": f"0220000000{n}",
                "nascimento": f"2000-01-0{n}"
            }

            usuarios.append(dados)

        response = self.client.get('/api/usuarios/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 3)
        
        for n in range(0,3):
            nome_esperado = usuarios[n]['nome']
            email_esperado = usuarios[n]['email']
            cpf_esperado = usuarios[n]['cpf']
            nascimento_esperado = date.fromisoformat(usuarios[n]['nascimento'])
            nascimento_recebido = date.fromisoformat(response.data[n]['nascimento'])
           
        
            self.assertEqual(response.data[n]['nome'], nome_esperado)
            self.assertEqual(response.data[n]['email'], email_esperado)
            self.assertEqual(response.data[n]['cpf'], cpf_esperado)
            self.assertEqual(nascimento_recebido, nascimento_esperado)

    def test_rota_get_usuarios_retorno_vazio(self):
        response = self.client.get('/api/usuarios/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 0)
