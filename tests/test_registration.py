import pytest
import sqlite3
import os
from registration.registration import create_db, add_user, authenticate_user, display_users

@pytest.fixture(scope="module")
def setup_database():
    """Testlerden önce veri tabanını oluşturmak ve testlerden sonra temizlemek için kullanılan test düzeneği."""
    create_db()
    yield
    try:
        os.remove('users.db')
    except PermissionError:
        pass

@pytest.fixture
def connection():
    """Test sırasında veri tabanı bağlantısı oluşturur ve testten sonra bağlantıyı kapatır."""
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()


def test_create_db(setup_database, connection):
    """Veri tabanı ve 'users' tablosunun oluşturulmasını test eder."""
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    table_exists = cursor.fetchone()
    assert table_exists, "'users' tablosu veri tabanında bulunmalıdır."

def test_add_new_user(setup_database, connection):
    """Yeni bir kullanıcının eklenmesini test eder."""
    add_user('testuser', 'testuser@example.com', 'password123')
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username='testuser';")
    user = cursor.fetchone()
    assert user, "Kullanıcı veri tabanına eklenmiş olmalıdır."

# İşte yazabileceğiniz bazı testler:
"""
Var olan bir kullanıcı adıyla kullanıcı eklemeye çalışmayı test etme.
Başarılı kullanıcı doğrulamasını test etme.
Var olmayan bir kullanıcıyla doğrulama yapmayı test etme.
Yanlış şifreyle doğrulama yapmayı test etme.
Kullanıcı listesinin doğru şekilde görüntülenmesini test etme.
"""
#1
def test_existing_name_login():
    """Var olan bir kullanıcı adıyla kullanıcı eklemeye çalışmayı test etme."""
    add_user('tester','tester@example.com', 'password123')
    response = add_user('tester','tester2@example.com', 'password1234')
    assert not response,"Aynı kullanıcı adına sahip kullanıcı eklenemez"
#4
def test_false_pass():
    """Yanlış şifreyle doğrulama yapmayı test etme."""
    add_user('tester23','tester23@example.com', 'password2303')
    response = authenticate_user('tester23','12345')
    assert not response,"Yanlış şifre ile doğrulama yapılamaz."
#2
def test_authenticate():
    """Başarılı kullanıcı doğrulamasını test etme."""
    add_user('tester23','tester23@example.com', 'password2303')
    response = authenticate_user('tester23','password2303')
    assert response,"Doğrulama başarılı :)"








