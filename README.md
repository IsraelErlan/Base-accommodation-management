כדי להריץ את הפרויקט -שרת צריך להריץ את קובץ NAIN.PY 
על מנת להעלות קובץ CSV של חיילים ולשבץ אותם בחדרים:POST http://localhost:8000/assignWithCsv ולצרף בבאדי קובץ CSV 
על מנת לקבל את רשימת ההמתנה של חיילים שאין להם עדיין חדר:GET http://localhost:8000/waitingList
על מנת לקבל חייל על פי מספרו האישי /{GET http://localhost:8000/search/{id
