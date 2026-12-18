SQLALCHEMY_DATABASE_URL = "sqlite:///./recomend_book_test.db"
import os 
os.environ['GOOGLE_BOOKS_API_KEY'] = 'minha_chave_google_book_test'

from sqlalchemy import case, create_engine, event
from sqlalchemy.orm import DeclarativeBase, sessionmaker

import pytest
#from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import NullPool, StaticPool
from src.usuarios.database import Base, get_db
from main import app
from src.utils.utils import get_http
from fastapi.testclient import TestClient
import httpx
from src.usuarios.model import Usuarios
from src.usuarios.auth import get_current_user
from src.recomenda.model import Recomendacao
# SQLITE use StaticPool e conect_args={"check_same_thread": False} 
@pytest.fixture(scope="session")
def test_engine():
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL,
        #poolclass=NullPool,
        poolclass=StaticPool,
        connect_args={"check_same_thread": False}
    )
    @event.listens_for(engine, "connect")
    def _desliga_transacao_do_driver(dbapi_conn, _):
        dbapi_conn.isolation_level = None

    @event.listens_for(engine, "begin")
    def _emite_begin(conn):
        conn.exec_driver_sql("BEGIN")
    return engine
@pytest.fixture(scope="session")
def setup_database(test_engine):
    with test_engine.begin() as conn:
        Base.metadata.create_all(bind=conn)

    yield

    with test_engine.begin() as conn:
        Base.metadata.drop_all(bind=conn)

    test_engine.dispose()


@pytest.fixture
def db_session(
    test_engine,
    setup_database
):
    conn = test_engine.connect()
    trans = conn.begin()

    test_sync_session = sessionmaker(
        bind=conn,
        expire_on_commit=False,
        join_transaction_mode="create_savepoint",
    )

    with test_sync_session() as session:
        try:
            yield session
        finally:
            session.close()
            trans.rollback()
            conn.close()

def handler(request: httpx.Request) -> httpx.Response:
    #print(request.url)
    match request.url:
      case "https://www.googleapis.com/books/v1/volumes?q=duna&key=minha_chave_google_book_test":
            return httpx.Response(
                200,
                json={ "kind": "books#volumes",
                    "totalItems": 1,
                    "items": [{
                "kind": "books#volume",
                "id": "q82uCgAAQBAJ",
              "etag": "E6wMGdfneuk",
      "selfLink": "https://www.googleapis.com/books/v1/volumes/q82uCgAAQBAJ",
      "volumeInfo": {
        "title": "Duna",
        "authors": [
          "Frank Herbert"
        ],
        "publisher": "Aleph",
        "publishedDate": "2015-09-16",
        "description": "A vida do jovem Paul Atreides está prestes a mudar radicalmente. Após a visita de uma mulher misteriosa, ele é obrigado a deixar seu planeta natal para sobreviver ao ambiente árido e severo de Arrakis, o Planeta Deserto. Envolvido numa intrincada teia política e religiosa, Paul divide-se entre as obrigações de herdeiro e seu treinamento nas doutrinas secretas de uma antiga irmandade, que vê nele a esperança de realização de um plano urdido há séculos. Ecos de profecias ancestrais também o cercam entre os nativos de Arrakis. Seria ele o eleito que tornaria viáveis seus sonhos e planos ocultos? Ao lado das trilogias Fundação, de Isaac Asimov, e O Senhor dos Anéis, de J. R. R. Tolkien, Duna é considerada uma das maiores obras de fantasia e ficção científica de todos os tempos. Um premiado best-seller já levado às telas de cinema pelas mãos do consagrado diretor David Lynch.",
        "industryIdentifiers": [
          {
            "type": "ISBN_13",
            "identifier": "9788576572374"
          },
          {
            "type": "ISBN_10",
            "identifier": "8576572370"
          }
        ],
        "readingModes": {
          "text": True,
          "image": True
        },
        "pageCount": 841,
        "printType": "BOOK",
        "categories": [
          "Fiction"
        ],
        "averageRating": 5,
        "ratingsCount": 1,
        "maturityRating": "NOT_MATURE",
        "allowAnonLogging": True,
        "contentVersion": "2.25.28.0.preview.3",
        "panelizationSummary": {
          "containsEpubBubbles": False,
          "containsImageBubbles": False
        },
        "imageLinks": {
          "smallThumbnail": "http://books.google.com/books/content?id=q82uCgAAQBAJ&printsec=frontcover&img=1&zoom=5&edge=curl&source=gbs_api",
          "thumbnail": "http://books.google.com/books/content?id=q82uCgAAQBAJ&printsec=frontcover&img=1&zoom=1&edge=curl&source=gbs_api"
        },
        "language": "pt-BR",
        "previewLink": "http://books.google.com.br/books?id=q82uCgAAQBAJ&printsec=frontcover&dq=duna&hl=&cd=1&source=gbs_api",
        "infoLink": "https://play.google.com/store/books/details?id=q82uCgAAQBAJ&source=gbs_api",
        "canonicalVolumeLink": "https://play.google.com/store/books/details?id=q82uCgAAQBAJ"
      },
      "saleInfo": {
        "country": "BR",
        "saleability": "FOR_SALE",
        "isEbook": True,
        "listPrice": {
          "amount": 61.52,
          "currencyCode": "BRL"
        },
        "retailPrice": {
          "amount": 61.52,
          "currencyCode": "BRL"
        },
        "buyLink": "https://play.google.com/store/books/details?id=q82uCgAAQBAJ&rdid=book-q82uCgAAQBAJ&rdot=1&source=gbs_api",
        "offers": [
          {
            "finskyOfferType": 1,
            "listPrice": {
              "amountInMicros": 61520000,
              "currencyCode": "BRL"
            },
            "retailPrice": {
              "amountInMicros": 61520000,
              "currencyCode": "BRL"
            },
            "giftable": True
          }
        ]
      },
      "accessInfo": {
        "country": "BR",
        "viewability": "PARTIAL",
        "embeddable": True,
        "publicDomain": False,
        "textToSpeechPermission": "ALLOWED",
        "epub": {
          "isAvailable": True,
          "acsTokenLink": "http://books.google.com.br/books/download/Duna-sample-epub.acsm?id=q82uCgAAQBAJ&format=epub&output=acs4_fulfillment_token&dl_type=sample&source=gbs_api"
        },
        "pdf": {
          "isAvailable": True,
          "acsTokenLink": "http://books.google.com.br/books/download/Duna-sample-pdf.acsm?id=q82uCgAAQBAJ&format=pdf&output=acs4_fulfillment_token&dl_type=sample&source=gbs_api"
        },
        "webReaderLink": "http://play.google.com/books/reader?id=q82uCgAAQBAJ&hl=&source=gbs_api",
        "accessViewStatus": "SAMPLE",
        "quoteSharingAllowed": False
      },
      "searchInfo": {
        "textSnippet": "Ao lado das trilogias Fundação, de Isaac Asimov, e O Senhor dos Anéis, de J. R. R. Tolkien, Duna é considerada uma das maiores obras de fantasia e ficção científica de todos os tempos."
      }
    }]}
    )
      case "https://www.googleapis.com/books/v1/volumes/q82uCgAAQBAJ?key=minha_chave_google_book_test":
        return httpx.Response(
                200,
                json={'kind': 'books#volume', 'id': 'q82uCgAAQBAJ', 'etag': 'XAqvg/UgbaQ', 'selfLink': 'https://www.googleapis.com/books/v1/volumes/q82uCgAAQBAJ', 'volumeInfo': {'title': 'Duna', 'authors': ['Frank Herbert'], 'publisher': 'Aleph', 'publishedDate': '2015-09-16', 'description': 'A vida do jovem Paul Atreides está prestes a mudar radicalmente. Após a visita de uma mulher misteriosa, ele é obrigado a deixar seu planeta natal para sobreviver ao ambiente árido e severo de Arrakis, o Planeta Deserto. Envolvido numa intrincada teia política e religiosa, Paul divide-se entre as obrigações de herdeiro e seu treinamento nas doutrinas secretas de uma antiga irmandade, que vê nele a esperança de realização de um plano urdido há séculos. Ecos de profecias ancestrais também o cercam entre os nativos de Arrakis. Seria ele o eleito que tornaria viáveis seus sonhos e planos ocultos? Ao lado das trilogias Fundação, de Isaac Asimov, e O Senhor dos Anéis, de J. R. R. Tolkien, Duna é considerada uma das maiores obras de fantasia e ficção científica de todos os tempos. Um premiado best-seller já levado às telas de cinema pelas mãos do consagrado diretor David Lynch.', 'industryIdentifiers': [{'type': 'ISBN_10', 'identifier': '8576572370'}, {'type': 'ISBN_13', 'identifier': '9788576572374'}], 'readingModes': {'text': True, 'image': True}, 'pageCount': 680, 'printedPageCount': 841, 'printType': 'BOOK', 'categories': ['Fiction / Science Fiction / General', 'Fiction / Fantasy / General'], 'averageRating': 5, 'ratingsCount': 1, 'maturityRating': 'NOT_MATURE', 'allowAnonLogging': True, 'contentVersion': '2.25.28.0.preview.3', 'panelizationSummary': {'containsEpubBubbles': False, 'containsImageBubbles': False}, 'imageLinks': {'smallThumbnail': 'http://books.google.com/books/publisher/content?id=q82uCgAAQBAJ&printsec=frontcover&img=1&zoom=5&edge=curl&imgtk=AFLRE71umqW1yFkDH-vRUD3NRBv4-vntxk2DXK-LOatfnzvAbXm2HoJUtk3_krsc_lz7jx3k5Jp2KVT3k996ZUhpy2S1j_55ehaVnrjjrFRl5qCgrdjVoD5XEALghQmHg-vzGK9Snc9e&source=gbs_api', 'thumbnail': 'http://books.google.com/books/publisher/content?id=q82uCgAAQBAJ&printsec=frontcover&img=1&zoom=1&edge=curl&imgtk=AFLRE710R_zi8jgid-qbegQuzcQwnj_UBrrxXlGyEi-BDG3w2Czgg2OWaIBlzGh0U4Dd-0dQirPlYNwuxNqRi9KUt6q9SUDmpdNkcqIAXjo9sPpNQ40_JvXvxM03e_o_IL0QSetVwQv1&source=gbs_api', 'small': 'http://books.google.com/books/publisher/content?id=q82uCgAAQBAJ&printsec=frontcover&img=1&zoom=2&edge=curl&imgtk=AFLRE73zYvt2F-6KFK7Gw7ugWa5k11TkkiALG-khJz1OHX2y1bNgirPxGlQ5Xv_v30rAR3a8Ky7HHUtCP-UOVrLcJ-sV-RCRjTEPrRxlDkrr3uw9TOZI9YDtenHRTXwkkXQHXo0Ke-x0&source=gbs_api', 'medium': 'http://books.google.com/books/publisher/content?id=q82uCgAAQBAJ&printsec=frontcover&img=1&zoom=3&edge=curl&imgtk=AFLRE72_wX07ZpKPg2L-CyA4cfG5LpfQZ64YhiyUBouc2RMY8l4VQrjWh1Lxt9o8T271xSqqUaLizKtPFZ-FBavf7iX3h-VOuyFI44NEfmpnDU0MVQ65eRcBVN9FLkua5RVMLfnd-0p3&source=gbs_api', 'large': 'http://books.google.com/books/publisher/content?id=q82uCgAAQBAJ&printsec=frontcover&img=1&zoom=4&edge=curl&imgtk=AFLRE70gbM6d4MEzEgYBwg_SOcxc7tH0uspHaAlG90XvSIQkJMZp3_WT_6VrlUgd86pfpb372CsLr9ONszjSiFYEyM8enyAfSYaT8ErlKhTs6zCC8Dv80OM7Y2VZAVbE-NEFBhWuGyGc&source=gbs_api', 'extraLarge': 'http://books.google.com/books/publisher/content?id=q82uCgAAQBAJ&printsec=frontcover&img=1&zoom=6&edge=curl&imgtk=AFLRE714S4l9XTKGTJMVsHzSrddUohW9dCwSQR1CiDvMG6pt-q6uTHUxI8ioGOPNCY8QtUCtS8iLxoC2edAPuN_Y4UUjAXnyd2cw209ZlHy9R-QUlQcE9D6JYZhZpDoTltOUF3HxPASW&source=gbs_api'}, 'language': 'pt-BR', 'previewLink': 'http://books.google.com.br/books?id=q82uCgAAQBAJ&hl=&source=gbs_api', 'infoLink': 'https://play.google.com/store/books/details?id=q82uCgAAQBAJ&source=gbs_api', 'canonicalVolumeLink': 'https://play.google.com/store/books/details?id=q82uCgAAQBAJ'}, 'layerInfo': {'layers': [{'layerId': 'geo', 'volumeAnnotationsVersion': '36'}]}, 'saleInfo': {'country': 'BR', 'saleability': 'FOR_SALE', 'isEbook': True, 'listPrice': {'amount': 61.52, 'currencyCode': 'BRL'}, 'retailPrice': {'amount': 61.52, 'currencyCode': 'BRL'}, 'buyLink': 'https://play.google.com/store/books/details?id=q82uCgAAQBAJ&rdid=book-q82uCgAAQBAJ&rdot=1&source=gbs_api', 'offers': [{'finskyOfferType': 1, 'listPrice': {'amountInMicros': 61520000, 'currencyCode': 'BRL'}, 'retailPrice': {'amountInMicros': 61520000, 'currencyCode': 'BRL'}, 'giftable': True}]}, 'accessInfo': {'country': 'BR', 'viewability': 'PARTIAL', 'embeddable': True, 'publicDomain': False, 'textToSpeechPermission': 'ALLOWED', 'epub': {'isAvailable': True, 'acsTokenLink': 'http://books.google.com.br/books/download/Duna-sample-epub.acsm?id=q82uCgAAQBAJ&format=epub&output=acs4_fulfillment_token&dl_type=sample&source=gbs_api'}, 'pdf': {'isAvailable': True, 'acsTokenLink': 'http://books.google.com.br/books/download/Duna-sample-pdf.acsm?id=q82uCgAAQBAJ&format=pdf&output=acs4_fulfillment_token&dl_type=sample&source=gbs_api'}, 'webReaderLink': 'http://play.google.com/books/reader?id=q82uCgAAQBAJ&hl=&source=gbs_api', 'accessViewStatus': 'SAMPLE', 'quoteSharingAllowed': False}}
    )

def handler_erro(request: httpx.Request) -> httpx.Response:
    match request.url:
      case "https://www.googleapis.com/books/v1/volumes?q=duna&key=minha_chave_google_book_test":
            return httpx.Response(
                404,
                json={'kind': 'books#volumes', 'totalItems': 0})
      case "https://www.googleapis.com/books/v1/volumes/q82uCgAAQBAJ?key=minha_chave_google_book_test":
        return httpx.Response(503, json={'error': {'code': 503, 'message': 'Service temporarily unavailable.', 'errors': [{'message': 'Service temporarily unavailable.', 'domain': 'global', 'reason': 'backendFailed'}]}})
    

#{'kind': 'books#volumes', 'totalItems': 0}
@pytest.fixture
def client(db_session,gerarUsuario):
    app.dependency_overrides[get_db] = lambda: db_session
    app.dependency_overrides[get_http] = lambda: httpx.AsyncClient(transport=httpx.MockTransport(handler))
    app.dependency_overrides[get_current_user] = lambda:gerarUsuario
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

@pytest.fixture
def client_erro(db_session):
    app.dependency_overrides[get_db] = lambda: db_session
    app.dependency_overrides[get_http] = lambda: httpx.AsyncClient(transport=httpx.MockTransport(handler_erro))
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

@pytest.fixture()
def gerarUsuario(db_session):
    usuario = Usuarios(nome="moises", email="moises@gmail.com", senha="senha123")
    db_session.add(usuario)
    db_session.commit() 
    db_session.refresh(usuario)
    return usuario

@pytest.fixture()
def gerarRecomendacao(db_session, gerarUsuario):
    recomendacao = Recomendacao(livro_id="q82uCgAAQBAJ", user_id=gerarUsuario.id)
    db_session.add(recomendacao)
    db_session.commit()
    db_session.refresh(recomendacao)
    return recomendacao

    
#DSQLALCHEMY_DATABASE_URL = "sqlite:///./recomend_book_test.db"


#SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


# from src.usuarios.model import Usuarios
# Base.metadata.create_all(bind=engine)