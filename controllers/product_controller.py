from flask import Blueprint, render_template, request, redirect, url_for, flash
from services.product_service import ProductService

product_bp = Blueprint("products", __name__)


@product_bp.route("/")
def index():
    products = ProductService.list_products()
    return render_template("product_list.html", products=products)


@product_bp.route("/productos/nuevo", methods=["GET", "POST"])
def new_product():
    if request.method == "POST":
        form = request.form
        data = {
            "nombre": form.get("nombre", "").strip(),
            "descripcion": form.get("descripcion", "").strip(),
            "precio": float(form.get("precio") or 0),
            "stock": int(form.get("stock") or 0),
        }
        ProductService.create_product(data)
        flash("Producto creado correctamente.", "success")
        return redirect(url_for("products.index"))

    return render_template("product_form.html", action="Crear", product={})


@product_bp.route("/productos/<int:product_id>/editar", methods=["GET", "POST"])
def edit_product(product_id):
    product = ProductService.get_product(product_id)
    if not product:
        flash("Producto no encontrado.", "danger")
        return redirect(url_for("products.index"))

    if request.method == "POST":
        form = request.form
        data = {
            "nombre": form.get("nombre", "").strip(),
            "descripcion": form.get("descripcion", "").strip(),
            "precio": float(form.get("precio") or 0),
            "stock": int(form.get("stock") or 0),
        }
        ProductService.update_product(product, data)
        flash("Producto actualizado correctamente.", "success")
        return redirect(url_for("products.index"))

    return render_template("product_form.html", action="Editar", product=product)


@product_bp.route("/productos/<int:product_id>/eliminar", methods=["POST"])
def delete_product(product_id):
    product = ProductService.get_product(product_id)
    if product:
        ProductService.delete_product(product)
        flash("Producto eliminado correctamente.", "success")
    else:
        flash("Producto no encontrado.", "danger")
    return redirect(url_for("products.index"))
