# 全球前 2% 科学家榜单子集（第 9 版）

John P.A. Ioannidis（2026），*August 2026 data-update for "Updated science-wide author databases of standardized citation indicators"*，Elsevier Data Repository，第 9 版，2026-10-07 发布。[DOI 10.17632/btchxktzyw.9](https://doi.org/10.17632/btchxktzyw.9)

下载日期为 2026-12-15。原数据集采用 [CC BY-NC 3.0](https://creativecommons.org/licenses/by-nc/3.0/) 许可。

## 筛选规则

在两份 Table 1 的数据表中，任一列 `sm-subfield-1` 或 `sm-subfield-2` 的值与 `Languages & Linguistics` 或 `Communication & Media Studies` 完全相等时，保留该行。CSV 使用 UTF-8，保留原表的全部列、列名、列顺序和命中行的原始顺序。

每个子领域按两个分类列的并集计数。同一行若命中两个子领域，会分别计入两个子领域，合并 CSV 中只保留一次。

| 榜单 | Languages & Linguistics | Communication & Media Studies | 同时命中 | 合并行数 |
| --- | ---: | ---: | ---: | ---: |
| 终身榜 | 890 | 585 | 28 | 1447 |
| 2025 单年榜 | 936 | 859 | 33 | 1762 |

## CSV 文件

| 文件 | 行数 | 来源工作表 |
| --- | ---: | --- |
| `linguistics_comm_career.csv` | 1447 | Table 1 终身榜的 `Data` |
| `key_career.csv` | 53 | Table 1 终身榜的 `Key` |
| `linguistics_comm_singleyr.csv` | 1762 | Table 1 单年榜的 `Data` |
| `key_singleyr.csv` | 53 | Table 1 单年榜的 `Key` |
| `thresholds_career.csv` | 176 | Table 2 终身门槛工作簿的完整 `SubField` 工作表 |

行数均不含 CSV 表头。字段说明 CSV 保留原工作表的表头和全部数据行。

## 原始工作簿

- `Table_1_Authors_career_2025_pubs_since_1788_wopp_extracted_202608.xlsx`
- `Table_1_Authors_singleyr_2025_pubs_since_1788_wopp_extracted_202608.xlsx`
- `Table_2_field_subfield_thresholds_career_2025_pubs_since_1788_wopp_extracted_202608.xlsx`

## Table 1 工作表与列名

两份工作簿的 `Key` 工作表均包含 `FIELD`、`BASIS`、`DESCRIPTION` 三列。

- 终身榜的 `Data` 工作表（53 列）含 `authfull`、`inst_name`、`cntry`、`np6025`、`firstyr`、`lastyr`、`rank (ns)`、`nc9625 (ns)`、`h25 (ns)`、`hm25 (ns)`、`nps (ns)`、`ncs (ns)`、`cpsf (ns)`、`ncsf (ns)`、`npsfl (ns)`、`ncsfl (ns)`、`c (ns)`、`npciting (ns)`、`cprat (ns)`、`np6025 cited9625 (ns)`、`self%`、`rank`、`nc9625`、`h25`、`hm25`、`nps`、`ncs`、`cpsf`、`ncsf`、`npsfl`、`ncsfl`、`c`、`npciting`、`cprat`、`np6025 cited9625`、`np6025_rw`、`nc9625_to_rw`、`nc9625_rw`、`sm-subfield-1`、`sm-subfield-1-frac`、`sm-subfield-2`、`sm-subfield-2-frac`、`sm-field`、`sm-field-frac`、`rank sm-subfield-1`、`rank sm-subfield-1 (ns)`、`sm-subfield-1 count`、`cosmo`、`n_cntry_10pct`、`cntry_10pct`、`top_cntry_career`、`top_cntry_share`、`cntry_cov`。
- 2025 单年榜的 `Data` 工作表（53 列）含 `authfull`、`inst_name`、`cntry`、`np6025`、`firstyr`、`lastyr`、`rank (ns)`、`nc2525 (ns)`、`h25 (ns)`、`hm25 (ns)`、`nps (ns)`、`ncs (ns)`、`cpsf (ns)`、`ncsf (ns)`、`npsfl (ns)`、`ncsfl (ns)`、`c (ns)`、`npciting (ns)`、`cprat (ns)`、`np6025 cited2525 (ns)`、`self%`、`rank`、`nc2525`、`h25`、`hm25`、`nps`、`ncs`、`cpsf`、`ncsf`、`npsfl`、`ncsfl`、`c`、`npciting`、`cprat`、`np6025 cited2525`、`np6025_rw`、`nc2525_to_rw`、`nc2525_rw`、`sm-subfield-1`、`sm-subfield-1-frac`、`sm-subfield-2`、`sm-subfield-2-frac`、`sm-field`、`sm-field-frac`、`rank sm-subfield-1`、`rank sm-subfield-1 (ns)`、`sm-subfield-1 count`、`cosmo`、`n_cntry_10pct`、`cntry_10pct`、`top_cntry_career`、`top_cntry_share`、`cntry_cov`。
