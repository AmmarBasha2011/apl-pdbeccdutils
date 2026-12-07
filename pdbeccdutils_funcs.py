"""مولّد تلقائياً — مكتبة pdbeccdutils لـ APL.

مكتبة pdbeccdutils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdbeccdutils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDBECCDUTILS_FUNCS = {
    "بدبيكدوتيلس_سكريبتس_باوندموليكول_كلي_PD_بي_بم_ماناجير": "pdbeccdutils.scripts.boundmolecule_cli.PDBeBmManager",
    "بدبيكدوتيلس_سكريبتس_باوندموليكول_كلي_PD_بي_بم_ماناجير_بروسيس_باوندموليكوليس": "pdbeccdutils.scripts.boundmolecule_cli.PDBeBmManager.process_boundmolecules",
    "بدبيكدوتيلس_سكريبتس_باوندموليكول_كلي_PD_بي_بم_ماناجير_بروسيس_سينجل_كومبونينت": "pdbeccdutils.scripts.boundmolecule_cli.PDBeBmManager.process_single_component",
    "بدبيكدوتيلس_سكريبتس_باوندموليكول_كلي_PD_بي_بم_ماناجير_بروسيس_ينتري": "pdbeccdutils.scripts.boundmolecule_cli.PDBeBmManager.process_entry",
    "بدبيكدوتيلس_سكريبتس_باوندموليكول_كلي_إنشاء_بارسير": "pdbeccdutils.scripts.boundmolecule_cli.create_parser",
    "بدبيكدوتيلس_سكريبتس_باوندموليكول_كلي_شغّل": "pdbeccdutils.scripts.boundmolecule_cli.run",
    "بدبيكدوتيلس_سكريبتس_بروسيس_كومبونينتس_سيف_كلي_PD_بي_تشيم_ماناجير": "pdbeccdutils.scripts.process_components_cif_cli.PDBeChemManager",
    "بدبيكدوتيلس_سكريبتس_بروسيس_كومبونينتس_سيف_كلي_PD_بي_تشيم_ماناجير_بروسيس_سينجل_كومبونينت": "pdbeccdutils.scripts.process_components_cif_cli.PDBeChemManager.process_single_component",
    "بدبيكدوتيلس_سكريبتس_بروسيس_كومبونينتس_سيف_كلي_PD_بي_تشيم_ماناجير_شغّل": "pdbeccdutils.scripts.process_components_cif_cli.PDBeChemManager.run",
    "بدبيكدوتيلس_سكريبتس_بروسيس_كومبونينتس_سيف_كلي_إنشاء_بارسير": "pdbeccdutils.scripts.process_components_cif_cli.create_parser",
    "بدبيكدوتيلس_سكريبتس_بروسيس_كومبونينتس_سيف_كلي_مين": "pdbeccdutils.scripts.process_components_cif_cli.main",
    "بدبيكدوتيلس_سكريبتس_بروسيس_كومبونينتس_سيف_كلي_هل_فاليد_مسار": "pdbeccdutils.scripts.process_components_cif_cli.is_valid_path",
    "بدبيكدوتيلس_سكريبتس_سيتوب_بوبتشيم_ليبراري_كلي_مين": "pdbeccdutils.scripts.setup_pubchem_library_cli.main",
    "بدبيكدوتيلس_كور_باوندموليكول_بارس_باوند_موليكوليس": "pdbeccdutils.core.boundmolecule.parse_bound_molecules",
    "بدبيكدوتيلس_كور_باوندموليكول_بارس_ليجاندس_فروم_برانتش_ستشيم": "pdbeccdutils.core.boundmolecule.parse_ligands_from_branch_scheme",
    "بدبيكدوتيلس_كور_باوندموليكول_بارس_ليجاندس_فروم_نونبولي_ستشيم": "pdbeccdutils.core.boundmolecule.parse_ligands_from_nonpoly_scheme",
    "بدبيكدوتيلس_كور_باوندموليكول_جد_بنتر_ينتري": "pdbeccdutils.core.boundmolecule.find_pntr_entry",
    "بدبيكدوتيلس_كور_باوندموليكول_ينفير_باوند_موليكوليس": "pdbeccdutils.core.boundmolecule.infer_bound_molecules",
    "بدبيكدوتيلس_كور_برد_ريدير_اقرأ_بدب_سيف_ملف": "pdbeccdutils.core.prd_reader.read_pdb_cif_file",
    "بدبيكدوتيلس_كور_برد_ريدير_اقرأ_بدب_كومبونينتس_ملف": "pdbeccdutils.core.prd_reader.read_pdb_components_file",
    "بدبيكدوتيلس_كور_برد_وريتير_إلى_بدب_كد_سيف_ملف": "pdbeccdutils.core.prd_writer.to_pdb_ccd_cif_file",
    "بدبيكدوتيلس_كور_برد_وريتير_إلى_بدب_نص": "pdbeccdutils.core.prd_writer.to_pdb_str",
    "بدبيكدوتيلس_كور_برد_وريتير_اكتب_موليكول": "pdbeccdutils.core.prd_writer.write_molecule",
    "بدبيكدوتيلس_كور_ديبيكتيونس_ديبيكتيون_فاليداتور": "pdbeccdutils.core.depictions.DepictionValidator",
    "بدبيكدوتيلس_كور_ديبيكتيونس_ديبيكتيون_فاليداتور_ديبيكتيون_سكور": "pdbeccdutils.core.depictions.DepictionValidator.depiction_score",
    "بدبيكدوتيلس_كور_ديبيكتيونس_ديبيكتيون_فاليداتور_عدد_بوند_كوليسيونس": "pdbeccdutils.core.depictions.DepictionValidator.count_bond_collisions",
    "بدبيكدوتيلس_كور_ديبيكتيونس_ديبيكتيون_فاليداتور_عدد_سوبوبتيمال_اتوم_بوسيتيونس": "pdbeccdutils.core.depictions.DepictionValidator.count_suboptimal_atom_positions",
    "بدبيكدوتيلس_كور_ديبيكتيونس_ديبيكتيون_فاليداتور_يملك_بوند_كروسينج": "pdbeccdutils.core.depictions.DepictionValidator.has_bond_crossing",
    "بدبيكدوتيلس_كور_ديبيكتيونس_ديبيكتيون_فاليداتور_يملك_ديجينيراتيد_اتوم_بوسيتيونس": "pdbeccdutils.core.depictions.DepictionValidator.has_degenerated_atom_positions",
    "بدبيكدوتيلس_كور_ديبيكتيونس_ديبيكتيون_ماناجير": "pdbeccdutils.core.depictions.DepictionManager",
    "بدبيكدوتيلس_كور_ديبيكتيونس_ديبيكتيون_ماناجير_ديبيكت_موليكول": "pdbeccdutils.core.depictions.DepictionManager.depict_molecule",
    "بدبيكدوتيلس_كور_فراجمينت_ليبراري_فراجمينت_ليبراري": "pdbeccdutils.core.fragment_library.FragmentLibrary",
    "بدبيكدوتيلس_كور_فراجمينت_ليبراري_فراجمينت_ليبراري_إلى_يماج": "pdbeccdutils.core.fragment_library.FragmentLibrary.to_image",
    "بدبيكدوتيلس_كور_فراجمينت_ليبراري_فراجمينت_ليبراري_جينيرات_كونفورميرس": "pdbeccdutils.core.fragment_library.FragmentLibrary.generate_conformers",
    "بدبيكدوتيلس_كور_كد_ريدير_CCD_ريدير_نتيجة": "pdbeccdutils.core.ccd_reader.CCDReaderResult",
    "بدبيكدوتيلس_كور_كد_ريدير_اقرأ_بدب_سيف_ملف": "pdbeccdutils.core.ccd_reader.read_pdb_cif_file",
    "بدبيكدوتيلس_كور_كد_ريدير_اقرأ_بدب_كومبونينتس_ملف": "pdbeccdutils.core.ccd_reader.read_pdb_components_file",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_بدب_كد_سيف_ملف": "pdbeccdutils.core.ccd_writer.to_pdb_ccd_cif_file",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_بدب_نص": "pdbeccdutils.core.ccd_writer.to_pdb_str",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_جسون_قاموس": "pdbeccdutils.core.ccd_writer.to_json_dict",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_جسون_نص": "pdbeccdutils.core.ccd_writer.to_json_str",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_سدف_نص": "pdbeccdutils.core.ccd_writer.to_sdf_str",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_كسمل_كسمل": "pdbeccdutils.core.ccd_writer.to_xml_xml",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_كسمل_نص": "pdbeccdutils.core.ccd_writer.to_xml_str",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_كسيز_نص": "pdbeccdutils.core.ccd_writer.to_xyz_str",
    "بدبيكدوتيلس_كور_كد_وريتير_إلى_كمل_نص": "pdbeccdutils.core.ccd_writer.to_cml_str",
    "بدبيكدوتيلس_كور_كد_وريتير_احذف_هيدروجينس": "pdbeccdutils.core.ccd_writer.remove_hydrogens",
    "بدبيكدوتيلس_كور_كد_وريتير_اكتب_موليكول": "pdbeccdutils.core.ccd_writer.write_molecule",
    "بدبيكدوتيلس_كور_كلك_ريدير_CLC_ريدير_نتيجة": "pdbeccdutils.core.clc_reader.CLCReaderResult",
    "بدبيكدوتيلس_كور_كلك_ريدير_اقرأ_بدب_سيف_ملف": "pdbeccdutils.core.clc_reader.read_pdb_cif_file",
    "بدبيكدوتيلس_كور_كلك_ريدير_اقرأ_كلك_سيف_ملف": "pdbeccdutils.core.clc_reader.read_clc_cif_file",
    "بدبيكدوتيلس_كور_كلك_ريدير_اقرأ_كلك_كومبونينتس_ملف": "pdbeccdutils.core.clc_reader.read_clc_components_file",
    "بدبيكدوتيلس_كور_كلك_ريدير_جلب_تشيم_كومب_بوندس": "pdbeccdutils.core.clc_reader.get_chem_comp_bonds",
    "بدبيكدوتيلس_كور_كلك_ريدير_ينفير_مولتيبل_تشيم_كومب": "pdbeccdutils.core.clc_reader.infer_multiple_chem_comp",
    "بدبيكدوتيلس_كور_كلك_وريتير_إلى_بدب_كلك_سيف_ملف": "pdbeccdutils.core.clc_writer.to_pdb_clc_cif_file",
    "بدبيكدوتيلس_كور_كلك_وريتير_إلى_بدب_نص": "pdbeccdutils.core.clc_writer.to_pdb_str",
    "بدبيكدوتيلس_كور_كلك_وريتير_إلى_كسمل_كسمل": "pdbeccdutils.core.clc_writer.to_xml_xml",
    "بدبيكدوتيلس_كور_كلك_وريتير_إلى_كمل_نص": "pdbeccdutils.core.clc_writer.to_cml_str",
    "بدبيكدوتيلس_كور_كلك_وريتير_اكتب_موليكول": "pdbeccdutils.core.clc_writer.write_molecule",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت": "pdbeccdutils.core.component.Component",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_جلب_سكافولدس": "pdbeccdutils.core.component.Component.get_scaffolds",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_جلب_سوبكومبونينتس": "pdbeccdutils.core.component.Component.get_subcomponents",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_جلب_كونفورمير": "pdbeccdutils.core.component.Component.get_conformer",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_فيتش_يكستيرنال_مابينجس": "pdbeccdutils.core.component.Component.fetch_external_mappings",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_كومبوت_2_د": "pdbeccdutils.core.component.Component.compute_2d",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_كومبوت_3_د": "pdbeccdutils.core.component.Component.compute_3d",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_لوكات_فراجمينت": "pdbeccdutils.core.component.Component.locate_fragment",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_ليبراري_سيرتش": "pdbeccdutils.core.component.Component.library_search",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_يكسبورت_2_د_انوتاتيون": "pdbeccdutils.core.component.Component.export_2d_annotation",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_يكسبورت_2_د_سفج": "pdbeccdutils.core.component.Component.export_2d_svg",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_يملك_ديجينيراتيد_كونفورمير": "pdbeccdutils.core.component.Component.has_degenerated_conformer",
    "بدبيكدوتيلس_كور_كومبونينت_كومبونينت_ينتشيكي_فروم_ردكيت_مطابقات_كد": "pdbeccdutils.core.component.Component.inchikey_from_rdkit_matches_ccd",
    "بدبيكدوتيلس_كور_موديلس_CCD_بروبيرتيس": "pdbeccdutils.core.models.CCDProperties",
    "بدبيكدوتيلس_كور_موديلس_اسيمبلي_ريسيدوي": "pdbeccdutils.core.models.AssemblyResidue",
    "بدبيكدوتيلس_كور_موديلس_اسيمبلي_ريسيدوي_إلى_قاموس": "pdbeccdutils.core.models.AssemblyResidue.to_dict",
    "بدبيكدوتيلس_كور_موديلس_باريتي_نتيجة": "pdbeccdutils.core.models.ParityResult",
    "بدبيكدوتيلس_كور_موديلس_باوند_موليكول": "pdbeccdutils.core.models.BoundMolecule",
    "بدبيكدوتيلس_كور_موديلس_باوند_موليكول_إلى_اربيجيو": "pdbeccdutils.core.models.BoundMolecule.to_arpeggio",
    "بدبيكدوتيلس_كور_موديلس_باوند_موليكول_إلى_قائمة": "pdbeccdutils.core.models.BoundMolecule.to_list",
    "بدبيكدوتيلس_كور_موديلس_باوند_موليكول_إلى_قاموس": "pdbeccdutils.core.models.BoundMolecule.to_dict",
    "بدبيكدوتيلس_كور_موديلس_باوند_موليكول_هل_يكويفالينت": "pdbeccdutils.core.models.BoundMolecule.is_equivalent",
    "بدبيكدوتيلس_كور_موديلس_ديبيكتيون_ساورك": "pdbeccdutils.core.models.DepictionSource",
    "بدبيكدوتيلس_كور_موديلس_ديبيكتيون_نتيجة": "pdbeccdutils.core.models.DepictionResult",
    "بدبيكدوتيلس_كور_موديلس_ديسكريبتور": "pdbeccdutils.core.models.Descriptor",
    "بدبيكدوتيلس_كور_موديلس_ريسيدوي": "pdbeccdutils.core.models.Residue",
    "بدبيكدوتيلس_كور_موديلس_ريسيدوي_إلى_اربيجيو": "pdbeccdutils.core.models.Residue.to_arpeggio",
    "بدبيكدوتيلس_كور_موديلس_ريسيدوي_إلى_قاموس": "pdbeccdutils.core.models.Residue.to_dict",
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس": "pdbeccdutils.core.models.ReleaseStatus",
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس_فروم_نص": "pdbeccdutils.core.models.ReleaseStatus.from_str",
    "بدبيكدوتيلس_كور_موديلس_سانيتيساتيون_نتيجة": "pdbeccdutils.core.models.SanitisationResult",
    "بدبيكدوتيلس_كور_موديلس_سجل_نوع": "pdbeccdutils.core.models.LogType",
    "بدبيكدوتيلس_كور_موديلس_سكافولدينج_ميثود": "pdbeccdutils.core.models.ScaffoldingMethod",
    "بدبيكدوتيلس_كور_موديلس_سوبستروكتور_مابينج": "pdbeccdutils.core.models.SubstructureMapping",
    "بدبيكدوتيلس_كور_موديلس_سوبكومبونينت": "pdbeccdutils.core.models.Subcomponent",
    "بدبيكدوتيلس_كور_موديلس_فراجمينت_ينتري": "pdbeccdutils.core.models.FragmentEntry",
    "بدبيكدوتيلس_كور_موديلس_كونفورمير_نوع": "pdbeccdutils.core.models.ConformerType",
    "بدبيكدوتيلس_كور_موديلس_مول_فروم_RD_كيت": "pdbeccdutils.core.models.MolFromRDKit",
    "بدبيكدوتيلس_كور_موديلس_ين_تش_I_فروم_RD_كيت": "pdbeccdutils.core.models.InChIFromRDKit",
    "بدبيكدوتيلس_كور_يكسيبتيونس_CCD_وتيلس_خطأ": "pdbeccdutils.core.exceptions.CCDUtilsError",
    "بدبيكدوتيلس_كور_يكسيبتيونس_ينتري_فيليد_استثناء": "pdbeccdutils.core.exceptions.EntryFailedException",
    "بدبيكدوتيلس_كومبوتاتيونس_باريتي_ميثود_كومبار_موليكوليس": "pdbeccdutils.computations.parity_method.compare_molecules",
    "بدبيكدوتيلس_هيلبيرس_دراوينج_جلب_دراوينج_سكال": "pdbeccdutils.helpers.drawing.get_drawing_scale",
    "بدبيكدوتيلس_هيلبيرس_دراوينج_دراو_موليكول": "pdbeccdutils.helpers.drawing.draw_molecule",
    "بدبيكدوتيلس_هيلبيرس_دراوينج_ساف_نو_يماج": "pdbeccdutils.helpers.drawing.save_no_image",
    "بدبيكدوتيلس_هيلبيرس_دراوينج_كونفيرت_سفج": "pdbeccdutils.helpers.drawing.convert_svg",
    "بدبيكدوتيلس_هيلبيرس_سيف_تولس_بريبروسيس_سيف_كاتيجوري": "pdbeccdutils.helpers.cif_tools.preprocess_cif_category",
    "بدبيكدوتيلس_هيلبيرس_سيف_تولس_جلب_برد_سيف_ينريتشيد_دير": "pdbeccdutils.helpers.cif_tools.get_prd_cif_enriched_dir",
    "بدبيكدوتيلس_هيلبيرس_سيف_تولس_جلب_برد_كود": "pdbeccdutils.helpers.cif_tools.get_prd_code",
    "بدبيكدوتيلس_هيلبيرس_سيف_تولس_جلب_بردك_كود": "pdbeccdutils.helpers.cif_tools.get_prdcc_code",
    "بدبيكدوتيلس_هيلبيرس_سيف_تولس_جلب_كد_سيف_ينريتشيد_دير": "pdbeccdutils.helpers.cif_tools.get_ccd_cif_enriched_dir",
    "بدبيكدوتيلس_هيلبيرس_سيف_تولس_فاليدات_ليجاند_سيف_كاتيجوريس": "pdbeccdutils.helpers.cif_tools.validate_ligand_cif_categories",
    "بدبيكدوتيلس_هيلبيرس_سيف_تولس_فاليدات_م_سيف_كاتيجوريس": "pdbeccdutils.helpers.cif_tools.validate_mm_cif_categories",
    "بدبيكدوتيلس_هيلبيرس_سيف_تولس_فيكس_وبداتيد_مسيف": "pdbeccdutils.helpers.cif_tools.fix_updated_mmcif",
    "بدبيكدوتيلس_هيلبيرس_كونفيرسيونس_ليستيت": "pdbeccdutils.helpers.conversions.listit",
    "بدبيكدوتيلس_هيلبيرس_كونفيرسيونس_نص_إلى_صحيح": "pdbeccdutils.helpers.conversions.str_to_int",
    "بدبيكدوتيلس_هيلبيرس_كونفيرسيونس_نص_إلى_عشري": "pdbeccdutils.helpers.conversions.str_to_float",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_تشانج_بوندس_نوع": "pdbeccdutils.helpers.mol_tools.change_bonds_type",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_جلب_كونفورمير": "pdbeccdutils.helpers.mol_tools.get_conformer",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_ردكيت_وبجيكت_بروبيرتي": "pdbeccdutils.helpers.mol_tools.rdkit_object_property",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_سانيتيز": "pdbeccdutils.helpers.mol_tools.sanitize",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_فيكس_كونفورمير": "pdbeccdutils.helpers.mol_tools.fix_conformer",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_فيكس_موليكول": "pdbeccdutils.helpers.mol_tools.fix_molecule",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_كوريكت_اتوم_كوردس": "pdbeccdutils.helpers.mol_tools.correct_atom_coords",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_مول_فروم_ينتشي": "pdbeccdutils.helpers.mol_tools.mol_from_inchi",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_هل_ديجينيرات_كونفورمير": "pdbeccdutils.helpers.mol_tools.is_degenerate_conformer",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_ينتشي_فروم_مول": "pdbeccdutils.helpers.mol_tools.inchi_from_mol",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_ينتشيكي_فروم_ينتشي": "pdbeccdutils.helpers.mol_tools.inchikey_from_inchi",
    "بدبيكدوتيلس_هيلبيرس_هيلبير_بوند_بدب_وردير": "pdbeccdutils.helpers.helper.bond_pdb_order",
    "بدبيكدوتيلس_هيلبيرس_هيلبير_تشيك_ارجس": "pdbeccdutils.helpers.helper.check_args",
    "بدبيكدوتيلس_هيلبيرس_هيلبير_جد_اتوم_فهرس": "pdbeccdutils.helpers.helper.find_atom_index",
    "بدبيكدوتيلس_هيلبيرس_هيلبير_جلب_اديتيونال_فيلدس": "pdbeccdutils.helpers.helper.get_additional_fields",
    "بدبيكدوتيلس_هيلبيرس_هيلبير_ريكويستس_إعادة_محاولة_سيسيون": "pdbeccdutils.helpers.helper.requests_retry_session",
    "بدبيكدوتيلس_هيلبيرس_هيلبير_ضبط_وب_لوجير": "pdbeccdutils.helpers.helper.set_up_logger",
    "بدبيكدوتيلس_هيلبيرس_هيلبير_فاليدات_مسار_يكسيستس": "pdbeccdutils.helpers.helper.validate_path_exists",
    "بدبيكدوتيلس_وتيلس_إعداد_جلب_بيانات_دير": "pdbeccdutils.utils.config.get_data_dir",
    "بدبيكدوتيلس_وتيلس_بوبتشيم_دونلودير_بوب_تشيم_دونلودير": "pdbeccdutils.utils.pubchem_downloader.PubChemDownloader",
    "بدبيكدوتيلس_وتيلس_بوبتشيم_دونلودير_بوب_تشيم_دونلودير_بروسيس_تيمبلات": "pdbeccdutils.utils.pubchem_downloader.PubChemDownloader.process_template",
    "بدبيكدوتيلس_وتيلس_بوبتشيم_دونلودير_بوب_تشيم_دونلودير_حدّث_كد_دير": "pdbeccdutils.utils.pubchem_downloader.PubChemDownloader.update_ccd_dir",
    "بدبيكدوتيلس_وتيلس_بوبتشيم_دونلودير_بوب_تشيم_دونلودير_حدّث_كد_ملف": "pdbeccdutils.utils.pubchem_downloader.PubChemDownloader.update_ccd_file",
    "بدبيكدوتيلس_وتيلس_بوبتشيم_دونلودير_دونلود_تيمبلات": "pdbeccdutils.utils.pubchem_downloader.download_template",
    "بدبيكدوتيلس_وتيلس_بوبتشيم_دونلودير_ريسكال_موليكول": "pdbeccdutils.utils.pubchem_downloader.rescale_molecule",
    "بدبيكدوتيلس_وتيلس_ويب_سيرفيسيس_جلب_اجريد_ونيتشيم_مابينج": "pdbeccdutils.utils.web_services.get_agreed_unichem_mapping",
    "بدبيكدوتيلس_وتيلس_ويب_سيرفيسيس_جلب_كل_ونيتشيم_مابينج": "pdbeccdutils.utils.web_services.get_all_unichem_mapping",
}

PDBECCDUTILS_CONSTS = {
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس_DEL": "pdbeccdutils.core.models.ReleaseStatus.DEL",
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس_HOLD": "pdbeccdutils.core.models.ReleaseStatus.HOLD",
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس_HPUB": "pdbeccdutils.core.models.ReleaseStatus.HPUB",
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس_NOT_SET": "pdbeccdutils.core.models.ReleaseStatus.NOT_SET",
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس_OBS": "pdbeccdutils.core.models.ReleaseStatus.OBS",
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس_REF_ONLY": "pdbeccdutils.core.models.ReleaseStatus.REF_ONLY",
    "بدبيكدوتيلس_كور_موديلس_ريليس_ستاتوس_REL": "pdbeccdutils.core.models.ReleaseStatus.REL",
    "بدبيكدوتيلس_كور_موديلس_سجل_نوع_ERROR": "pdbeccdutils.core.models.LogType.ERROR",
    "بدبيكدوتيلس_كور_موديلس_سجل_نوع_ديبيكتيون_SCORE": "pdbeccdutils.core.models.LogType.DEPICTION_SCORE",
    "بدبيكدوتيلس_كور_موديلس_سجل_نوع_ديبيكتيون_فيليد": "pdbeccdutils.core.models.LogType.DEPICTION_FAILED",
    "بدبيكدوتيلس_كور_موديلس_سجل_نوع_وارنينج": "pdbeccdutils.core.models.LogType.WARNING",
    "بدبيكدوتيلس_هيلبيرس_دراوينج_MIN_IMG_ديمينسيون": "pdbeccdutils.helpers.drawing.MIN_IMG_DIMENSION",
    "بدبيكدوتيلس_هيلبيرس_مول_تولس_ميتالس_SMART": "pdbeccdutils.helpers.mol_tools.METALS_SMART",
}

IMPORT_MODULES = ['pdbeccdutils', 'pdbeccdutils.computations.parity_method', 'pdbeccdutils.core.boundmolecule', 'pdbeccdutils.core.ccd_reader', 'pdbeccdutils.core.ccd_writer', 'pdbeccdutils.core.clc_reader', 'pdbeccdutils.core.clc_writer', 'pdbeccdutils.core.component', 'pdbeccdutils.core.depictions', 'pdbeccdutils.core.exceptions', 'pdbeccdutils.core.fragment_library', 'pdbeccdutils.core.models', 'pdbeccdutils.core.prd_reader', 'pdbeccdutils.core.prd_writer', 'pdbeccdutils.helpers.cif_tools', 'pdbeccdutils.helpers.conversions', 'pdbeccdutils.helpers.drawing', 'pdbeccdutils.helpers.helper', 'pdbeccdutils.helpers.mol_tools', 'pdbeccdutils.scripts.boundmolecule_cli', 'pdbeccdutils.scripts.process_components_cif_cli', 'pdbeccdutils.scripts.setup_pubchem_library_cli', 'pdbeccdutils.utils.config', 'pdbeccdutils.utils.pubchem_downloader', 'pdbeccdutils.utils.web_services']
IMPORT_CHECK = r"(?<![\w.])(?:pdbeccdutils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDBECCDUTILS_HELP = [
    "# pdbeccdutils - مكتبة pdbeccdutils للغة APL",
]

_PDBECCDUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdbeccdutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDBECCDUTILS_CONSTS:
        return PDBECCDUTILS_CONSTS[word]
    if word in PDBECCDUTILS_FUNCS:
        return PDBECCDUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDBECCDUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDBECCDUTILS_TOKEN.sub(_pdbeccdutils_replace, text)
