import maya.cmds as cmds

def createPrimitive(self):
        item = self.primitive_listWidget.currentItem()
        if not item:
            cmds.warning("กรุณาเลือก primitive ก่อนครับ")
            return
        prim = item.text().lower()
        name = self._name_lineEdit.text() or prim

        if prim == "cube":
            cmds.polyCube(name=name)
        elif prim == "sphere":
            cmds.polySphere(name=name)
        elif prim == "cone":
            cmds.polyCone(name=name)
        elif prim == "torus":
            cmds.polyTorus(name=name)
