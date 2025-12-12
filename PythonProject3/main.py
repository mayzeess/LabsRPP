import cherrypy
from models import db, Animal
import os


class Page:

    def render_template(self, filename, **kwargs):
        path = os.path.join(os.path.dirname(__file__), 'templates', filename)
        with open(path, encoding='utf-8') as f:
            html = f.read()
        for key, value in kwargs.items():
            html = html.replace(f"{{{{ {key} }}}}", str(value))
        return html

    @cherrypy.expose
    def index(self):
        rows = ""
        for a in Animal.select():
            rows += f"<tr><td>{a.id}</td><td>{a.name}</td><td>{a.breed}</td><td>{a.age}</td>"
            rows += (f"<td><a class='btn edit' href='/edit?id={a.id}'>изменить</a> "
                     f"<a class='btn delete' href='/delete?id={a.id}'>удалить</a></td></tr>")
        return self.render_template("index.html", animal_rows=rows)

    @cherrypy.expose
    def add(self, name=None, breed=None, age=None):
        if cherrypy.request.method == 'POST':
            Animal.create(name=name, breed=breed, age=int(age))
            raise cherrypy.HTTPRedirect('/')
        return self.render_template("add.html")

    @cherrypy.expose
    def edit(self, id=None, name=None, breed=None, age=None):
        animal = Animal.get_or_none(Animal.id == id)
        if not animal:
            return "Животное не найдено"
        if cherrypy.request.method == 'POST':
            animal.name = name
            animal.breed = breed
            animal.age = int(age)
            animal.save()
            raise cherrypy.HTTPRedirect('/')
        return self.render_template("edit.html", id=animal.id,
                                    name=animal.name, breed=animal.breed, age=animal.age)

    @cherrypy.expose
    def delete(self, id=None):
        Animal.delete_by_id(id)
        raise cherrypy.HTTPRedirect('/')


if __name__ == '__main__':
    db.connect()
    db.create_tables([Animal])
    conf = {
        '/': {'tools.sessions.on': True},
        '/static': {
            'tools.staticdir.on': True,
            'tools.staticdir.dir': os.path.join(os.path.dirname(__file__), 'static')
        }
    }
    cherrypy.quickstart(Page(), '/', conf)
