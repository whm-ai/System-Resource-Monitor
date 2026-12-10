# System Resource Monitor

برنامج لمراقبة موارد الجهاز (CPU, RAM, Disk, Processes) بواجهة داكنة، لمادة أنظمة التشغيل.

## التشغيل

```
pip install -r requirements.txt
python main.py
```

## الملفات

| الملف | الوظيفة |
|---|---|
| main.py | تشغيل البرنامج |
| monitor.py | قراءة البيانات من النظام عبر psutil |
| gui.py | الواجهة الرسومية |
| config.py | الألوان والإعدادات |

## الميزات

- CPU و RAM و Disk مباشرة مع تغيير اللون عند 70% و 90%
- رسم بياني لاستهلاك CPU لآخر 60 ثانية
- جدول العمليات مع الترتيب بالنقر على العمود والبحث
- إنهاء عملية مع رسالة تأكيد ومنع العمليات الحساسة

## مفاهيم أنظمة التشغيل

Process, PID, Process States, CPU Utilization, Memory Management (RSS), Disk Usage, System Calls, Process Termination.
