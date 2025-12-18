from app import app, db
try:
    from flask_migrate import Migrate, MigrateCommand
    MIGRATE_AVAILABLE = True
except Exception:
    Migrate = None
    MigrateCommand = None
    MIGRATE_AVAILABLE = False

from flask.cli import with_appcontext
import click

# CLI helper to run migrations and other admin tasks if needed
@app.cli.command('create-migration')
@with_appcontext
def create_migration():
    """Create a new migration (wrapper for flask db migrate)"""
    if not MIGRATE_AVAILABLE:
        click.echo("Flask-Migrate is not installed. Run: pip install Flask-Migrate")
        return
    click.echo('Please run: flask db migrate -m "Add category column"')

@app.cli.command('apply-migration')
@with_appcontext
def apply_migration():
    """Apply migrations (wrapper for flask db upgrade)"""
    if not MIGRATE_AVAILABLE:
        click.echo("Flask-Migrate is not installed. Run: pip install Flask-Migrate")
        return
    click.echo('Please run: flask db upgrade')
