from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Usuario
from .serializers import UsuarioSerializer

class UsuarioView(APIView):
    def post(self, request):
        try:
            serializer = UsuarioSerializer(data=request.data)
            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, 201)
            else:
                return Response(serializer.errors, 400)
        except:
            return Response({'msg': 'A criação falhou'}, 401)

    def get(self, request, email=None):
        if email:
            try:
                usuario = Usuario.objects.get(email=email)
            except Usuario.DoesNotExist:
                return Response({'msg': 'Usuário não encontrado'}, 404)


            serializer = UsuarioSerializer(usuario)
            return Response(serializer.data)

        usuarios = Usuario.objects.all()
        serializer = UsuarioSerializer(usuarios, many=True)

        return Response(serializer.data)

    def patch(self, request, id=None):
        try:
            usuario = Usuario.objects.get(id=id)

            serializer = UsuarioSerializer(
                usuario,
                data=request.data,
                partial=True
            )
            
            if serializer.is_valid():
                serializer.save()
                return Response({'msg': 'Usuário atualizado com sucesso!'}, 200)
            return Response(serializer.errors, 401)
        except Usuario.DoesNotExist:
            return Response({'msg':'Usuário não encontrado'}, 404)
            
    

    def delete(self, request, email=None, id=None):
        try:
            if id is not None:
                usuario = Usuario.objects.filter(id=id).first()
                usuario.delete()
                
                return Response({'msg':'Usuário deletado com sucesso!'}, 204)
            elif email is not None:
                usuario = Usuario.objects.filter(email=email).first()
                usuario.delete()

                return Response({'msg':'Usuário deletado com sucesso!'}, 204)
            else:
                return Response({'msg':'Erro!'}, 400)
            
        except:
            return Response({'msg':'Usuário não encontrado'}, 404)