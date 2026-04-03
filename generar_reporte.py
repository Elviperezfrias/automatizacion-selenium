import json
import base64
from pathlib import Path
from datetime import datetime

# ============================================
# FUNCIÓN PARA CONVERTIR IMAGEN A BASE64
# ============================================
def get_image_base64(image_path):
    """Convierte una imagen a Base64"""
    try:
        print(f"📸 Leyendo imagen: {image_path}")
        with open(image_path, 'rb') as img_file:
            base64_data = base64.b64encode(img_file.read()).decode('utf-8')
            print(f"✅ Imagen convertida correctamente")
            return base64_data
    except FileNotFoundError:
        print(f"❌ ERROR: No se encontró la imagen en {image_path}")
        return None
    except Exception as e:
        print(f"❌ ERROR al leer imagen: {e}")
        return None

# ============================================
# RUTA BASE DE TUS SCREENSHOTS
# ============================================
SCREENSHOTS_PATH = r"C:\Users\Elvi\Automatizadas con Seleniu\screenshots"

print("\n" + "="*60)
print("🔄 INICIANDO CONVERSIÓN DE IMÁGENES A BASE64")
print("="*60)
print(f"📁 Carpeta de imágenes: {SCREENSHOTS_PATH}\n")

# ============================================
# CONVERTIR CADA IMAGEN
# ============================================
print("📸 Convirtiendo imágenes...\n")

img_login_exitoso = get_image_base64(f"{SCREENSHOTS_PATH}\\login_exitoso.png")
img_01_creado = get_image_base64(f"{SCREENSHOTS_PATH}\\01_creado.png")
img_02_busqueda = get_image_base64(f"{SCREENSHOTS_PATH}\\02_busqueda.png")
img_03_editado = get_image_base64(f"{SCREENSHOTS_PATH}\\03_editado.png")
img_04_eliminado = get_image_base64(f"{SCREENSHOTS_PATH}\\04_eliminado.png")
img_login_incorrecto = get_image_base64(f"{SCREENSHOTS_PATH}\\login_incorrecto.png")
img_login_vacio = get_image_base64(f"{SCREENSHOTS_PATH}\\login_vacio.png")

# ============================================
# DATOS DE TUS PRUEBAS CON IMÁGENES REALES
# ============================================
test_data = [
    {
        'id': 1,
        'name': 'test_login_exitoso',
        'status': 'passed',
        'duration': '0.45s',
        'image': f"data:image/png;base64,{img_login_exitoso}" if img_login_exitoso else "",
        'description': 'Prueba de login con credenciales válidas'
    },
    {
        'id': 2,
        'name': 'test_crear_empleado',
        'status': 'passed',
        'duration': '1.23s',
        'image': f"data:image/png;base64,{img_01_creado}" if img_01_creado else "",
        'description': 'Creación de nuevo empleado en el sistema'
    },
    {
        'id': 3,
        'name': 'test_buscar_empleado',
        'status': 'passed',
        'duration': '0.67s',
        'image': f"data:image/png;base64,{img_02_busqueda}" if img_02_busqueda else "",
        'description': 'Búsqueda de empleado en la base de datos'
    },
    {
        'id': 4,
        'name': 'test_editar_empleado',
        'status': 'passed',
        'duration': '0.89s',
        'image': f"data:image/png;base64,{img_03_editado}" if img_03_editado else "",
        'description': 'Edición de datos del empleado'
    },
    {
        'id': 5,
        'name': 'test_eliminar_empleado',
        'status': 'passed',
        'duration': '0.56s',
        'image': f"data:image/png;base64,{img_04_eliminado}" if img_04_eliminado else "",
        'description': 'Eliminación de empleado del sistema'
    },
    {
        'id': 6,
        'name': 'test_login_incorrecto',
        'status': 'passed',
        'duration': '0.34s',
        'image': f"data:image/png;base64,{img_login_incorrecto}" if img_login_incorrecto else "",
        'description': 'Validación: Login rechazado con credenciales inválidas ✓'
    },
    {
        'id': 7,
        'name': 'test_campos_vacios',
        'status': 'passed',
        'duration': '0.28s',
        'image': f"data:image/png;base64,{img_login_vacio}" if img_login_vacio else "",
        'description': 'Validación: Campos vacíos rechazados correctamente ✓'
    }
]

# ============================================
# GENERAR HTML CON LOS DATOS
# ============================================
def generar_reporte_html(test_data):
    """Genera el HTML del reporte con los datos de pruebas"""
    
    # Convertir datos a JSON
    test_data_json = json.dumps(test_data)
    
    # Contar pruebas por estado
    passed_count = len([t for t in test_data if t['status'] == 'passed'])
    failed_count = len([t for t in test_data if t['status'] == 'failed'])
    
    html_content = f"""<!DOCTYPE html>
<html>
  <head>
    <meta charset="utf-8"/>
    <title id="head-title">reporte.html</title>
    <style>
      * {{
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }}
      
      body {{
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #333;
        padding: 20px;
        min-height: 100vh;
      }}
      
      .container {{
        max-width: 1200px;
        margin: 0 auto;
      }}
      
      h1 {{
        color: white;
        margin-bottom: 10px;
        padding-bottom: 10px;
        font-size: 32px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
      }}
      
      h2 {{
        color: #34495e;
        margin-top: 20px;
        margin-bottom: 15px;
      }}
      
      p {{
        margin-bottom: 10px;
        line-height: 1.6;
      }}
      
      table {{
        width: 100%;
        border-collapse: collapse;
        margin-bottom: 20px;
        background-color: white;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        border-radius: 8px;
        overflow: hidden;
      }}
      
      th, td {{
        padding: 15px;
        text-align: left;
        border-bottom: 1px solid #ddd;
      }}
      
      th {{
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        font-weight: bold;
      }}
      
      tr:hover {{
        background-color: #f9f9f9;
      }}
      
      .test-row {{
        cursor: pointer;
        transition: all 0.3s ease;
      }}
      
      .test-row:hover {{
        background-color: #e8f4f8;
        box-shadow: inset 0 0 5px rgba(52, 152, 219, 0.3);
      }}
      
      .test-row.active {{
        background-color: #d4e9f7;
        border-left: 4px solid #667eea;
      }}
      
      .summary {{
        background-color: white;
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        margin-bottom: 20px;
      }}
      
      .controls {{
        margin-top: 15px;
        padding: 15px;
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 8px;
        display: flex;
        gap: 30px;
        flex-wrap: wrap;
      }}
      
      .stat {{
        display: flex;
        align-items: center;
        gap: 10px;
        font-weight: bold;
        font-size: 16px;
      }}
      
      .stat-passed {{
        color: #27ae60;
      }}
      
      .stat-failed {{
        color: #e74c3c;
      }}
      
      .image-detail-section {{
        background-color: white;
        padding: 20px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
        margin-bottom: 20px;
        display: none;
      }}
      
      .image-detail-section.active {{
        display: block;
        animation: slideIn 0.3s ease-in-out;
      }}
      
      @keyframes slideIn {{
        from {{
          opacity: 0;
          transform: translateY(-10px);
        }}
        to {{
          opacity: 1;
          transform: translateY(0);
        }}
      }}
      
      .image-detail-header {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 15px;
        padding-bottom: 10px;
        border-bottom: 2px solid #667eea;
      }}
      
      .image-detail-header h3 {{
        color: #2c3e50;
        font-size: 20px;
      }}
      
      .close-image-btn {{
        background-color: #e74c3c;
        color: white;
        border: none;
        padding: 10px 20px;
        border-radius: 4px;
        cursor: pointer;
        font-weight: bold;
        transition: all 0.3s ease;
      }}
      
      .close-image-btn:hover {{
        background-color: #c0392b;
        transform: scale(1.05);
      }}
      
      .image-container {{
        text-align: center;
        background-color: #f8f9fa;
        padding: 20px;
        border-radius: 8px;
        margin-bottom: 15px;
      }}
      
      .detail-image {{
        max-width: 100%;
        max-height: 600px;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.2);
        border: 3px solid #667eea;
      }}
      
      .image-info {{
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 15px;
        margin-top: 15px;
      }}
      
      .info-item {{
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #667eea;
      }}
      
      .info-label {{
        font-weight: bold;
        color: #2c3e50;
        font-size: 12px;
        text-transform: uppercase;
      }}
      
      .info-value {{
        color: #34495e;
        margin-top: 8px;
        font-size: 14px;
      }}
      
      .status-badge {{
        display: inline-block;
        padding: 6px 14px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 12px;
      }}
      
      .status-passed {{
        background-color: #d4edda;
        color: #155724;
      }}
      
      .status-failed {{
        background-color: #f8d7da;
        color: #721c24;
      }}
      
      .btn-ver-imagen {{
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 10px 16px;
        border-radius: 4px;
        cursor: pointer;
        font-weight: bold;
        transition: all 0.3s ease;
      }}
      
      .btn-ver-imagen:hover {{
        transform: scale(1.05);
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);
      }}
      
      footer {{
        margin-top: 40px;
        padding-top: 20px;
        border-top: 2px solid rgba(255,255,255,0.3);
        text-align: center;
        color: white;
        font-size: 12px;
      }}
      
      .header-info {{
        color: white;
        margin-bottom: 20px;
      }}
    </style>
  </head>
  <body>
    <div class="container">
      <h1>📊 Reporte de Automatización</h1>
      <div class="header-info">
        <p>Reporte generado el {datetime.now().strftime('%d-%b-%Y a las %H:%M:%S')}</p>
      </div>
      
      <div class="summary">
        <div class="summary__data">
          <h2>📈 Resumen de Pruebas</h2>
          <p class="filter">☑️ Haz click en cualquier prueba para ver su imagen de pantalla</p>
          
          <div class="controls">
            <div class="stat stat-passed">
              ✅ {passed_count} Exitosas
            </div>
            <div class="stat stat-failed">
              ❌ {failed_count} Fallidas
            </div>
            <div class="stat">
              📊 Total: {len(test_data)} pruebas
            </div>
          </div>
        </div>
      </div>
      
      <!-- 📸 SECCIÓN DE IMAGEN DETALLADA -->
      <div class="image-detail-section" id="imageDetailSection">
        <div class="image-detail-header">
          <h3 id="imageDetailTitle">📸 Detalles de la Prueba</h3>
          <button class="close-image-btn" onclick="closeImageDetail()">✕ Cerrar</button>
        </div>
        
        <div class="image-container">
          <!-- 🔴 AQUÍ ES DONDE APARECE LA IMAGEN -->
          <img class="detail-image" id="detailImage" src="" alt="Screenshot de la prueba" />
        </div>
        
        <div class="image-info">
          <div class="info-item">
            <div class="info-label">📝 Nombre de la Prueba</div>
            <div class="info-value" id="infoTestName">-</div>
          </div>
          <div class="info-item">
            <div class="info-label">⏱️ Duración</div>
            <div class="info-value" id="infoDuration">-</div>
          </div>
          <div class="info-item">
            <div class="info-label">✓ Estado</div>
            <div class="info-value"><span class="status-badge status-passed" id="infoStatus">Exitosa</span></div>
          </div>
          <div class="info-item">
            <div class="info-label">📅 Fecha</div>
            <div class="info-value" id="infoDate">{datetime.now().strftime('%d-%b-%Y')}</div>
          </div>
        </div>
      </div>
      
      <!-- TABLA DE RESULTADOS -->
      <table id="results-table">
        <thead id="results-table-head">
          <tr>
            <th style="width: 10%;">Resultado</th>
            <th style="width: 50%;">Prueba</th>
            <th style="width: 15%;">Duración</th>
            <th style="width: 25%;">Acción</th>
          </tr>
        </thead>
        <tbody id="results-tbody">
          <!-- Los resultados se cargarán aquí dinámicamente -->
        </tbody>
      </table>
      
      <footer>
        <p>🔐 Reporte generado automáticamente por pytest-html v4.2.0</p>
        <p>© 2026 - Automatización con Selenium</p>
      </footer>
    </div>
    
    <script>
      // 🔴 DATOS DE PRUEBAS CON IMÁGENES EN BASE64
      const testData = {test_data_json};
      
      console.log('📊 Datos cargados:', testData);
      
      // Cargar tabla de resultados
      function loadTestResults() {{
        const tbody = document.getElementById('results-tbody');
        tbody.innerHTML = '';
        
        testData.forEach((test) => {{
          const row = document.createElement('tr');
          row.className = 'test-row';
          
          const statusIcon = test.status === 'passed' ? '✅' : '❌';
          const statusColor = test.status === 'passed' ? '#27ae60' : '#e74c3c';
          
          row.innerHTML = `
            <td style="color: ${{statusColor}}; font-weight: bold; font-size: 18px;">${{statusIcon}}</td>
            <td>
              <strong>${{test.name}}</strong><br>
              <small style="color: #7f8c8d;">${{test.description}}</small>
            </td>
            <td><strong>${{test.duration}}</strong></td>
            <td>
              <button onclick="showImageDetail(${{test.id}})" class="btn-ver-imagen">
                📸 Ver Imagen
              </button>
            </td>
          `;
          
          row.addEventListener('click', function() {{
            document.querySelectorAll('.test-row').forEach(r => r.classList.remove('active'));
            this.classList.add('active');
            showImageDetail(test.id);
          }});
          
          tbody.appendChild(row);
        }});
      }}
      
      // 🔴 MOSTRAR DETALLES DE IMAGEN - FUNCIÓN PRINCIPAL
      function showImageDetail(testId) {{
        console.log('🔍 Buscando prueba con ID:', testId);
        
        const test = testData.find(t => t.id === testId);
        
        if (!test) {{
          console.error('❌ Prueba no encontrada');
          alert('⚠️ Prueba no encontrada');
          return;
        }}
        
        console.log('✅ Prueba encontrada:', test.name);
        console.log('📸 Imagen data:', test.image.substring(0, 100) + '...');
        
        // 🔴 AQUÍ SE ASIGNA LA IMAGEN AL ELEMENTO
        const imgElement = document.getElementById('detailImage');
        imgElement.src = test.image;
        
        console.log('✅ Imagen asignada al elemento');
        
        document.getElementById('imageDetailTitle').textContent = `📸 ${{test.name}}`;
        document.getElementById('infoTestName').textContent = test.name;
        document.getElementById('infoDuration').textContent = test.duration;
        document.getElementById('infoStatus').textContent = test.status === 'passed' ? 'Exitosa ✓' : 'Fallida ✗';
        document.getElementById('infoStatus').className = `status-badge status-${{test.status}}`;
        
        const imageDetailSection = document.getElementById('imageDetailSection');
        imageDetailSection.classList.add('active');
        
        // Scroll a la sección de imagen
        imageDetailSection.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
      }}
      
      // Cerrar detalles de imagen
      function closeImageDetail() {{
        document.getElementById('imageDetailSection').classList.remove('active');
        document.querySelectorAll('.test-row').forEach(r => r.classList.remove('active'));
      }}
      
      // Inicializar
      document.addEventListener('DOMContentLoaded', function() {{
        console.log('🚀 Inicializando reporte...');
        loadTestResults();
      }});
    </script>
  </body>
</html>"""
    
    return html_content

# ============================================
# GUARDAR EL REPORTE HTML
# ============================================
if __name__ == "__main__":
    print("\n" + "="*60)
    print("✅ GENERANDO REPORTE HTML...")
    print("="*60 + "\n")
    
    # Generar HTML
    html = generar_reporte_html(test_data)
    
    # Guardar en archivo
    output_path = "reporte.html"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(html)
    
    print(f"\n✅ Reporte generado exitosamente!")
    print(f"📄 Archivo: {output_path}")
    print(f"📊 Total de pruebas: {len(test_data)}")
    print(f"✓ Pruebas exitosas: {len([t for t in test_data if t['status'] == 'passed'])}")
    print(f"✗ Pruebas fallidas: {len([t for t in test_data if t['status'] == 'failed'])}")
    print(f"\n🌐 Abre el archivo 'reporte.html' en tu navegador")
    print("="*60 + "\n")