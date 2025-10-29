from mysql.connector.pooling import MySQLConnectionPool, Error
from flask import current_app, g

def init_db_pool(app):
    """Initialize MySQL connection pool."""
    try:
        app.db_pool = MySQLConnectionPool(
            pool_name="mypool",
            pool_size=60,  # Adjust based on your needs
            pool_reset_session=True,
            host=app.config['MYSQL_HOST'],
            user=app.config['MYSQL_USER'],
            password=app.config['MYSQL_PASSWORD'],
            database=app.config['MYSQL_DB']
        )
        app.logger.info("Database connection pool initialized successfully")
    except Error as e:
        app.logger.error(f"Failed to initialize database pool: {e}")
        raise Exception(f"Failed to initialize database pool: {e}")

def get_db_connection():
    if 'db' not in g:
        if not hasattr(current_app, 'db_pool'):
            current_app.logger.error("Database connection pool not initialized")
            return None
        try:
            conn = current_app.db_pool.get_connection()
            if conn is None:
                current_app.logger.error("get_connection returned None")
                return None
            if not conn.is_connected():
                current_app.logger.warning("Connection not active, attempting reconnect...")
                conn.reconnect(attempts=3, delay=1)
                if not conn.is_connected():
                    current_app.logger.error("Reconnect failed")
                    return None
            g.db = conn
            current_app.logger.debug("Database connection retrieved successfully")
        except Error as e:
            current_app.logger.error(f"Error getting DB connection: {e}")
            return None
    return g.db

def close_db(e=None):
    """Close the database connection."""
    db = g.pop('db', None)
    if db is not None:
        try:
            if hasattr(db, 'is_connected') and db.is_connected():
                db.close()
                current_app.logger.debug("Database connection closed")
        except Error as e:
            current_app.logger.error(f"Error closing database connection: {e}")