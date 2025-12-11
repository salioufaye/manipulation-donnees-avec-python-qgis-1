# Python Console
# Use iface to access QGIS API interface or type '?' for more info
# Security warning: typing commands from an untrusted source can harm your computer

chemin="C:/Users/mameg/Downloads/Polution/Projet_python.qgz"
projet =QgsProject.instance()
ok =projet.read(chemin)
print(ok)

chemin="C:/Users/mameg/Downloads/Polution/Projet_python2.qgz"
projet = QgsProject.instance()
print(projet)
<QgsProject: '' (singleton instance)>

*******************************************************************
#Lire un projet qgis

projet.read("C:/Users/mameg/Downloads/Polution/Projet_python2.qgz")
True

**********************************************************************
#Ajouter une couche:
-----------------------------------------------------------------------
path = "C:/Users/mameg/Downloads/Polution/SHP/mrc_s.shp"
couche =QgsVectorLayer(path, "mrc_s", "ogr")
projet.addMapLayer(couche)
<QgsVectorLayer: 'mrc_s' (ogr)>

************************************************************************************
iface.addVectorLayer("C:/Users/mameg/Downloads/Polution/SHP/mrc_s.shp","mrc_s", "ogr")
<QgsVectorLayer: 'mrc_s' (ogr)>

# acceder à la iste des couches
couches = projet.mapLayers()
print(couches)
{'arron_l_336a5cdc_1e0f_46a1_816c_e32ee25f357f': <QgsVectorLayer: 'arron_l' (ogr)>, 
'mrc_s_3ac7922a_613e_4332_9a80_d7415c32a35a': <QgsVectorLayer: 'mrc_s' (ogr)>, 
'mrc_s_ee4019b7_2f58_4788_bbe4_bd70f79afac1': <QgsVectorLayer: 'mrc_s' (ogr)>, 
'regio_s_508932f4_75e5_4e26_bf12_42d14f99f956': <QgsVectorLayer: 'regio_s' (ogr)>
}
------------------------------------------------------------------------------------------
------------------------------------------------------------------------------------------
#pour Arcgis pro: 

import arcpy

# Chemin du fichier (shapefile, feature class, etc.)
chemin = r"C:/Users/mameg/Downloads/Polution/SHP/mrc_s.shp"

# On récupère le projet ArcGIS Pro ouvert
projet = arcpy.mp.ArcGISProject("CURRENT")

# On récupère la carte active
carte = projet.activeMap

# On ajoute la couche
carte.addDataFromPath(chemin)

# Sauvegarde du projet si nécessaire
projet.save()
------------------------------------------------------------------------------------------------------
------------------------------------------------------------------------------------------------------

| Action             | QGIS (PyQGIS)                          | ArcGIS (ArcPy)                      |
| ------------------ | -------------------------------------- | ----------------------------------- |
| Charger une couche | `QgsVectorLayer(chemin, "nom", "ogr")` | `addDataFromPath(chemin)`           |
| Ajouter au projet  | `projet.addMapLayer(couche)`           | `carte.addDataFromPath(chemin)`     |
| Accéder au projet  | `QgsProject.instance()`                | `arcpy.mp.ArcGISProject("CURRENT")` |
| Accéder à la carte | pas nécessaire                         | `projet.activeMap`                  |


----------------------------------------------------------------------------------------------------

# Python Console
# Use iface to access QGIS API interface or type '?' for more info
# Security warning: typing commands from an untrusted source can harm your computer

couches =projet.mapLayers()
print(couches)
{'regio_s_508932f4_75e5_4e26_bf12_42d14f99f956': <QgsVectorLayer: 'regio_s' (ogr)>}
exec(Path('C:/Users/mameg/AppData/Local/Temp/tmpvw74r2gf').read_text())
regio_s
exec(Path('C:/Users/mameg/AppData/Local/Temp/tmpna40huwu').read_text())
regio_s

couches = projet.mapLayers()
print(couches)
{'mrc_s_1aae88ea_fe46_467d_8d4b_a5e4b7501d12': <QgsVectorLayer: 'mrc_s' (ogr)>, 'regio_s_508932f4_75e5_4e26_bf12_42d14f99f956': <QgsVectorLayer: 'regio_s' (ogr)>}
exec(Path('C:/Users/mameg/AppData/Local/Temp/tmp25yov0u7').read_text())
mrc_s
regio_s

mrc =projet.mapLayersByName("mrc_s")
print(mrc_s)
Traceback (most recent call last):
  File "C:\PROGRA~1\QGIS33~1.3\apps\Python39\lib\code.py", line 90, in runcode
    exec(code, self.locals)
  File "<input>", line 1, in <module>
NameError: name 'mrc_s' is not defined
print(mrc)
----------------------------------------------------------------------------------
[<QgsVectorLayer: 'mrc_s' (ogr)>]
exec(Path('C:/Users/mameg/AppData/Local/Temp/tmpaifu3gqw').read_text())
mrc_s_1aae88ea_fe46_467d_8d4b_a5e4b7501d12
regio_s_508932f4_75e5_4e26_bf12_42d14f99f956
mrc = projet.mapLayer('mrc_s_1aae88ea_fe46_467d_8d4b_a5e4b7501d12')
print(mrc)
-----------------------------------------------------------------------------
<QgsVectorLayer: 'mrc_s' (ogr)>
print(mrc.extent())
<QgsRectangle: -79.76532426607646187 44.99135971895329078, -56.93492670398089928 62.58246570128598307>
mrc.selectAll()
--------------------------------------------------------------------------------------------------
mrc.selectByExpression('"MRC_NM_MRC"=\'Avignon\'',QgsVectorLayer.SetSelection )
c.selectByExpression('"MRS_NM_MRC"=\'Avignon\'',QgsVectorLayer.SetSelection )
mrc.selectByExpression('"MRC_NM_MRC"=\'Avignon\'',QgsVectorLayer.SetSelection)
mrc.selectByExpression('"MRC_NM_MRC"=\'Abitibi\'',QgsVectorLayer.SetSelection)
mrc.selectByExpression('"MRS_NM_MRC"=\'Abitibi\'',QgsVectorLayer.SetSelection)
mrc.removeSelection()
---------------------------------------------------------------------------------
entite =next(mrc.getFeatures())
print(entite)
<qgis._core.QgsFeature object at 0x000001BA7CAB5040>
print(entite[1])
Municipalité régionale de comté géographique
print(entite[0])
50 02 0040 000
print(entite[2])
371
print(entite[3])
Trois-Rivières
print(entite[4])
04
entites = mrc.getFeatures()
entite=next(entites)
print(entite[1])
Municipalité régionale de comté géographique
entite=next(entites)
print(entite)
<qgis._core.QgsFeature object at 0x000001BA7CAB5040>
print(entite[1])
MRC (incluant les territoires autochtones)
entite=next(entites)
print(entite[1])
Municipalité régionale de comté

*********************************************************************************************

#Pour les champs:
print(mrc)
<QgsVectorLayer: 'mrc_s' (ogr)>
#Pour chercher tous les champs:
champs = mrc.fields()
print(champs)

<qgis._core.QgsFields object at 0x000001BA7CA85DC0>
print(champs.name())
Traceback (most recent call last):
  File "C:\PROGRA~1\QGIS33~1.3\apps\Python39\lib\code.py", line 90, in runcode
    exec(code, self.locals)
  File "<input>", line 1, in <module>
AttributeError: 'QgsFields' object has no attribute 'name'
print(champs)

<qgis._core.QgsFields object at 0x000001BA7CA85DC0>
print(champs.count())
8
print(champs.names())
['MRS_NO_IND', 'MRS_DE_IND', 'MRS_CO_MRC', 'MRS_NM_MRC', 'MRS_CO_REG', 'MRS_NM_REG', 'MRS_CO_REF', 'MRS_CO_VER']
exec(Path('C:/Users/mameg/AppData/Local/Temp/tmpx9mpnhz9').read_text())
<QgsField: MRS_NO_IND (String)>
<QgsField: MRS_DE_IND (String)>
<QgsField: MRS_CO_MRC (String)>
<QgsField: MRS_NM_MRC (String)>
<QgsField: MRS_CO_REG (String)>
<QgsField: MRS_NM_REG (String)>
<QgsField: MRS_CO_REF (String)>
<QgsField: MRS_CO_VER (String)>
exec(Path('C:/Users/mameg/AppData/Local/Temp/tmpqv3cfkz1').read_text())
--------------------------------------------------------------------------------------------------
for i in range(champs.count()):
   print(champs.at(i).name())

MRS_NO_IND
MRS_DE_IND
MRS_CO_MRC
MRS_NM_MRC
MRS_CO_REG
MRS_NM_REG
MRS_CO_REF
MRS_CO_VER
----------------------------------------------------------------------------------------------------

