import logging

import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
logger = logging.getLogger(__name__)
pytestmark = pytest.mark.api


@pytest.fixture
def api():
    with requests.Session() as session:
        yield session


def send(api, method, path, expected_status, **kwargs):
    logger.info("%s %s", method, path)
    response = api.request(method, BASE_URL + path, timeout=15, **kwargs)
    logger.info("%s %s devolvio HTTP %s", method, path, response.status_code)
    assert response.status_code == expected_status, response.text[:300]
    assert response.headers.get("Content-Type", "").startswith("application/json")
    return response.json()


def test_obtener_post(api):
    post = send(api, "GET", "/posts/1", 200)

    assert {"id", "userId", "title", "body"} <= post.keys()
    assert post["id"] == 1
    assert post["userId"] == 1
    assert isinstance(post["title"], str) and post["title"].strip()
    assert isinstance(post["body"], str) and post["body"].strip()


def test_crear_post(api):
    payload = {"userId": 1, "title": "Proyecto final QA", "body": "Prueba de creacion"}
    post = send(api, "POST", "/posts", 201, json=payload)

    assert isinstance(post.get("id"), int) and post["id"] > 0
    assert {key: post[key] for key in payload} == payload


def test_eliminar_post(api):
    assert send(api, "DELETE", "/posts/1", 200) == {}


def test_obtener_post_inexistente(api):
    assert send(api, "GET", "/posts/999999", 404) == {}


def test_consultar_comentarios_del_post(api):
    post = send(api, "GET", "/posts/1", 200)
    assert post["id"] == 1

    comments = send(api, "GET", f"/posts/{post['id']}/comments", 200)
    assert isinstance(comments, list) and comments
    for comment in comments:
        assert comment["postId"] == post["id"]
        assert isinstance(comment["id"], int) and comment["id"] > 0
        assert isinstance(comment["body"], str) and comment["body"].strip()
