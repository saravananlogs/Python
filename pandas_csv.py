import json
import pandas as pd
from openpyxl import load_workbook
import csv
from pandas.io.json import json_normalize
works_data = json_normalize([
            {
                "_id": "4PjC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.175Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.memory",
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "memory"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "memory": {
                            "actual": {
                                "free": 2314559488,
                                "used": {
                                    "bytes": 6152617984,
                                    "pct": 0.7266
                                }
                            },
                            "free": 2314559488,
                            "swap": {
                                "free": 6117031936,
                                "total": 16520241152,
                                "used": {
                                    "bytes": 10403209216,
                                    "pct": 0.6297
                                }
                            },
                            "total": 8467177472,
                            "used": {
                                "bytes": 6152617984,
                                "pct": 0.7266
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "4fjC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.182Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.filesystem",
                        "duration": 2005300,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "filesystem"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "filesystem": {
                            "available": 65081749504,
                            "device_name": "C:\\",
                            "files": 0,
                            "free": 65081749504,
                            "free_files": 0,
                            "mount_point": "C:\\",
                            "total": 162615259136,
                            "type": "fixed",
                            "used": {
                                "bytes": 97533509632,
                                "pct": 0.5998
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "4vjC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.182Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.filesystem",
                        "duration": 2005300,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "filesystem"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "filesystem": {
                            "available": 145816301568,
                            "device_name": "D:\\",
                            "files": 0,
                            "free": 145816301568,
                            "free_files": 0,
                            "mount_point": "D:\\",
                            "total": 178241138688,
                            "type": "fixed",
                            "used": {
                                "bytes": 32424837120,
                                "pct": 0.1819
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "4_jC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.182Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.cpu",
                        "duration": 3009700,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "cpu"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "cpu": {
                            "cores": 4,
                            "idle": {
                                "pct": 3.4626
                            },
                            "iowait": {
                                "pct": 0
                            },
                            "irq": {
                                "pct": 0
                            },
                            "nice": {
                                "pct": 0
                            },
                            "softirq": {
                                "pct": 0
                            },
                            "steal": {
                                "pct": 0
                            },
                            "system": {
                                "pct": 0.3078
                            },
                            "total": {
                                "pct": 0.5374
                            },
                            "user": {
                                "pct": 0.2296
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "5PjC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.185Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.fsstat",
                        "duration": 3006300,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "fsstat"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "fsstat": {
                            "count": 2,
                            "total_files": 0,
                            "total_size": {
                                "free": 210898051072,
                                "total": 340856397824,
                                "used": 129958346752
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "5fjC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.185Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.socket.summary",
                        "duration": 7016100,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "socket_summary"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "socket": {
                            "summary": {
                                "all": {
                                    "count": 235,
                                    "listening": 65
                                },
                                "tcp": {
                                    "all": {
                                        "close_wait": 5,
                                        "count": 187,
                                        "established": 102,
                                        "listening": 65,
                                        "time_wait": 15
                                    }
                                },
                                "udp": {
                                    "all": {
                                        "count": 48
                                    }
                                }
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "5vjC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.193Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.network",
                        "duration": 10026300,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "network"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "network": {
                            "in": {
                                "bytes": 509378,
                                "dropped": 0,
                                "errors": 0,
                                "packets": 2571
                            },
                            "name": "VirtualBox Host-Only Network #27",
                            "out": {
                                "bytes": 1169237,
                                "dropped": 0,
                                "errors": 0,
                                "packets": 4061
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "5_jC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.193Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.network",
                        "duration": 10026300,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "network"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "network": {
                            "in": {
                                "bytes": 0,
                                "dropped": 0,
                                "errors": 0,
                                "packets": 0
                            },
                            "name": "Local Area Connection* 2",
                            "out": {
                                "bytes": 0,
                                "dropped": 0,
                                "errors": 0,
                                "packets": 0
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "6PjC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.193Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.network",
                        "duration": 10026300,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "network"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "network": {
                            "in": {
                                "bytes": 60717372,
                                "dropped": 0,
                                "errors": 0,
                                "packets": 73530
                            },
                            "name": "Ethernet",
                            "out": {
                                "bytes": 16728096,
                                "dropped": 0,
                                "errors": 0,
                                "packets": 82365
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            },
            {
                "_id": "6fjC_2sB8nrbcKRqGl8Q",
                "_index": "metricbeat-7.2.0-2019.07.09-000001",
                "_score": 1.0,
                "_source": {
                    "@timestamp": "2019-07-17T11:47:18.193Z",
                    "agent": {
                        "ephemeral_id": "81487961-f2cf-4119-9d79-190c7596b691",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "2580a695-9811-4d2d-86c9-f9d1ca222daf",
                        "type": "metricbeat",
                        "version": "7.2.0"
                    },
                    "ecs": {
                        "version": "1.0.0"
                    },
                    "event": {
                        "dataset": "system.network",
                        "duration": 10026300,
                        "module": "system"
                    },
                    "host": {
                        "architecture": "x86_64",
                        "hostname": "BLR1-LT1HTRZF2",
                        "id": "26010263-2ea6-4652-a893-bc5dfcfcf0e3",
                        "name": "BLR1-LT1HTRZF2",
                        "os": {
                            "build": "16299.1087",
                            "family": "windows",
                            "kernel": "10.0.16299.1087 (WinBuild.160101.0800)",
                            "name": "Windows 10 Pro",
                            "platform": "windows",
                            "version": "10.0"
                        }
                    },
                    "metricset": {
                        "name": "network"
                    },
                    "service": {
                        "type": "system"
                    },
                    "system": {
                        "network": {
                            "in": {
                                "bytes": 0,
                                "dropped": 0,
                                "errors": 0,
                                "packets": 0
                            },
                            "name": "Wi-Fi",
                            "out": {
                                "bytes": 0,
                                "dropped": 0,
                                "errors": 0,
                                "packets": 0
                            }
                        }
                    },
                    "tags": [
                        "10.75.250.39"
                    ]
                },
                "_type": "_doc"
            }
        ])
works_data=works_data.drop(['_id', '_index', '_score', '_source.agent.ephemeral_id', '_source.agent.id', '_source.agent.type', '_source.agent.version', '_source.ecs.version', '_source.host.architecture', '_source.host.hostname', '_source.host.id', '_source.host.os.build', '_source.host.os.kernel', '_source.host.os.name', '_source.host.os.platform', '_source.host.os.version', '_source.service.type', '_source.system.cpu.iowait.pct', '_source.system.cpu.irq.pct', '_source.system.cpu.nice.pct', '_source.system.cpu.softirq.pct', '_source.system.cpu.steal.pct', '_source.system.filesystem.available', '_source.system.filesystem.files', '_source.system.filesystem.free_files', '_source.system.filesystem.mount_point', '_source.system.filesystem.total', '_source.system.filesystem.type', '_source.system.filesystem.used.bytes', '_source.system.fsstat.count', '_source.system.fsstat.total_files', '_source.system.fsstat.total_size.free', '_source.system.fsstat.total_size.total', '_source.system.fsstat.total_size.used', '_source.system.memory.actual.free', '_source.system.memory.actual.used.bytes', '_source.system.memory.free', '_source.system.memory.swap.free', '_source.system.memory.swap.total', '_source.system.memory.swap.used.bytes', '_source.system.memory.total', '_source.system.memory.used.bytes', '_source.system.network.in.bytes', '_source.system.network.out.bytes', '_source.system.socket.summary.all.count', '_source.system.socket.summary.all.listening', '_source.system.socket.summary.tcp.all.close_wait', '_source.system.socket.summary.tcp.all.count', '_source.system.socket.summary.tcp.all.established', '_source.system.socket.summary.tcp.all.listening', '_source.system.socket.summary.tcp.all.time_wait', '_source.system.socket.summary.udp.all.count', '_type',
'_source.event.duration','_source.event.module'], axis=1)
works_data=works_data.rename()
works_data.to_excel("metricbeat.xlsx", index=False)

