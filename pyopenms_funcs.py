"""مولّد تلقائياً — مكتبة pyopenms لـ APL.

مكتبة pyopenms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyopenms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYOPENMS_FUNCS = {
    "بيوبينمس_ادونس_ابلي_ادونس": "pyopenms.addons.apply_addons",
    "بيوبينمس_ادونس_ادون": "pyopenms.addons.addon",
    "بيوبينمس_ادونس_بروفورما_إلى_AA_تسلسل": "pyopenms.addons.proforma.toAASequence",
    "بيوبينمس_ادونس_بروفورما_إلى_نص": "pyopenms.addons.proforma.toString",
    "بيوبينمس_ادونس_بروفورما_جلب_AA_تسلسل_كونفيرسيون_يسويس": "pyopenms.addons.proforma.getAASequenceConversionIssues",
    "بيوبينمس_ادونس_بروفورما_جلب_MZ": "pyopenms.addons.proforma.getMZ",
    "بيوبينمس_ادونس_بروفورما_جلب_سبيكتروم_جينيراتيون_يسويس": "pyopenms.addons.proforma.getSpectrumGenerationIssues",
    "بيوبينمس_ادونس_بروفورما_جلب_ماس_كالكولاتيون_يسويس": "pyopenms.addons.proforma.getMassCalculationIssues",
    "بيوبينمس_ادونس_بروفورما_جلب_مونو_ويغت": "pyopenms.addons.proforma.getMonoWeight",
    "بيوبينمس_ادونس_بروفورما_جينيرات_سبيكتروم": "pyopenms.addons.proforma.generateSpectrum",
    "بيوبينمس_ادونس_بروفورما_كان_جينيرات_سبيكتروم": "pyopenms.addons.proforma.canGenerateSpectrum",
    "بيوبينمس_ادونس_بروفورما_كان_كالكولات_ماس": "pyopenms.addons.proforma.canCalculateMass",
    "بيوبينمس_ادونس_بروفورما_هل_ريبريسينتابل_اس_AA_تسلسل": "pyopenms.addons.proforma.isRepresentableAsAASequence",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_إلى_ارو": "pyopenms.addons.peptideidentificationlist.to_arrow",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_إلى_باركويت": "pyopenms.addons.peptideidentificationlist.to_parquet",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_إلى_بسم_ارو": "pyopenms.addons.peptideidentificationlist.to_psm_arrow",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_إلى_بسم_دف": "pyopenms.addons.peptideidentificationlist.to_psm_df",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_إلى_بسم_قبكس": "pyopenms.addons.peptideidentificationlist.to_psm_qpx",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_إلى_دف": "pyopenms.addons.peptideidentificationlist.to_df",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_إلى_قبكس": "pyopenms.addons.peptideidentificationlist.to_qpx",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_بسم_كولومنس": "pyopenms.addons.peptideidentificationlist.psm_columns",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_جلب_بسم_دف": "pyopenms.addons.peptideidentificationlist.get_psm_df",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_جلب_بسم_كولومنس": "pyopenms.addons.peptideidentificationlist.get_psm_columns",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_جلب_دف": "pyopenms.addons.peptideidentificationlist.get_df",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_حدّث_سكوريس_فروم_دف": "pyopenms.addons.peptideidentificationlist.update_scores_from_df",
    "بيوبينمس_ادونس_بيبتيديدينتيفيكاتيونليست_دف_كولومنس": "pyopenms.addons.peptideidentificationlist.df_columns",
    "بيوبينمس_ادونس_بيبكسملفيل_حمّل": "pyopenms.addons.pepxmlfile.load",
    "بيوبينمس_ادونس_بيبكسملفيل_ستور": "pyopenms.addons.pepxmlfile.store",
    "بيوبينمس_ادونس_بيك_1_د_إلى_صف": "pyopenms.addons.peak1d.to_tuple",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة": "pyopenms.addons.datavalue_class.DataValue",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_إلى_داوبل": "pyopenms.addons.datavalue_class.DataValue.toDouble",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_إلى_داوبل_قائمة": "pyopenms.addons.datavalue_class.DataValue.toDoubleList",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_إلى_صحيح": "pyopenms.addons.datavalue_class.DataValue.toInt",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_إلى_صحيح_قائمة": "pyopenms.addons.datavalue_class.DataValue.toIntList",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_إلى_منطقي": "pyopenms.addons.datavalue_class.DataValue.toBool",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_إلى_نص": "pyopenms.addons.datavalue_class.DataValue.toString",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_إلى_نص_قائمة": "pyopenms.addons.datavalue_class.DataValue.toStringList",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_قيمة_نوع": "pyopenms.addons.datavalue_class.DataValue.valueType",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_هل_يمبتي": "pyopenms.addons.datavalue_class.DataValue.isEmpty",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_نوع": "pyopenms.addons.datavalue_class.DataType",
    "بيوبينمس_ادونس_ريجيستير_يليمينت_عروض": "pyopenms.addons.register_element_views",
    "بيوبينمس_ادونس_سينجليتونس_ماك_سينجليتون_كالابل": "pyopenms.addons.singletons.make_singleton_callable",
    "بيوبينمس_ادونس_فيتوريفينديرالجوريثميتابويدينت_شغّل_فروم_دف": "pyopenms.addons.featurefinderalgorithmmetaboident.run_from_df",
    "بيوبينمس_ادونس_فيتوريماب_إلى_ارو": "pyopenms.addons.featuremap.to_arrow",
    "بيوبينمس_ادونس_فيتوريماب_إلى_بيبتيد_دف": "pyopenms.addons.featuremap.to_peptide_df",
    "بيوبينمس_ادونس_فيتوريماب_إلى_دف": "pyopenms.addons.featuremap.to_df",
    "بيوبينمس_ادونس_فيتوريماب_بيبتيد_دف_كولومنس": "pyopenms.addons.featuremap.peptide_df_columns",
    "بيوبينمس_ادونس_فيتوريماب_جلب_اسيجنيد_بيبتيد_يدينتيفيكاتيونس": "pyopenms.addons.featuremap.get_assigned_peptide_identifications",
    "بيوبينمس_ادونس_فيتوريماب_جلب_دف": "pyopenms.addons.featuremap.get_df",
    "بيوبينمس_ادونس_فيتوريماب_جلب_دف_كولومنس": "pyopenms.addons.featuremap.get_df_columns",
    "بيوبينمس_ادونس_فيتوريماب_دف_كولومنس": "pyopenms.addons.featuremap.df_columns",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_إلى_ارو": "pyopenms.addons.xipmparquetfile.to_arrow",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_إلى_دف": "pyopenms.addons.xipmparquetfile.to_df",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_جلب_اناليت_دف": "pyopenms.addons.xipmparquetfile.get_analyte_df",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_جلب_اناليت_قاموس": "pyopenms.addons.xipmparquetfile.get_analyte_dict",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_جلب_بيانات_قاموس": "pyopenms.addons.xipmparquetfile.get_data_dict",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_جلب_شغّل_دف": "pyopenms.addons.xipmparquetfile.get_run_df",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_جلب_شغّل_قاموس": "pyopenms.addons.xipmparquetfile.get_run_dict",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_دف_كولومنس": "pyopenms.addons.xipmparquetfile.df_columns",
    "بيوبينمس_ادونس_كسيبمباركويتفيل_كويري_بيك_مابس": "pyopenms.addons.xipmparquetfile.query_peak_maps",
    "بيوبينمس_ادونس_كسيكباركويتفيل_إلى_ارو": "pyopenms.addons.xicparquetfile.to_arrow",
    "بيوبينمس_ادونس_كسيكباركويتفيل_إلى_دف": "pyopenms.addons.xicparquetfile.to_df",
    "بيوبينمس_ادونس_كسيكباركويتفيل_جلب_اناليت_دف": "pyopenms.addons.xicparquetfile.get_analyte_df",
    "بيوبينمس_ادونس_كسيكباركويتفيل_جلب_اناليت_قاموس": "pyopenms.addons.xicparquetfile.get_analyte_dict",
    "بيوبينمس_ادونس_كسيكباركويتفيل_جلب_بيانات_قاموس": "pyopenms.addons.xicparquetfile.get_data_dict",
    "بيوبينمس_ادونس_كسيكباركويتفيل_جلب_شغّل_دف": "pyopenms.addons.xicparquetfile.get_run_df",
    "بيوبينمس_ادونس_كسيكباركويتفيل_جلب_شغّل_قاموس": "pyopenms.addons.xicparquetfile.get_run_dict",
    "بيوبينمس_ادونس_كسيكباركويتفيل_دف_كولومنس": "pyopenms.addons.xicparquetfile.df_columns",
    "بيوبينمس_ادونس_كسيكباركويتفيل_كويري_تشروماتوجرامس": "pyopenms.addons.xicparquetfile.query_chromatograms",
    "بيوبينمس_ادونس_كسيمباركويتفيل_إلى_ارو": "pyopenms.addons.ximparquetfile.to_arrow",
    "بيوبينمس_ادونس_كسيمباركويتفيل_إلى_دف": "pyopenms.addons.ximparquetfile.to_df",
    "بيوبينمس_ادونس_كسيمباركويتفيل_جلب_اناليت_دف": "pyopenms.addons.ximparquetfile.get_analyte_df",
    "بيوبينمس_ادونس_كسيمباركويتفيل_جلب_اناليت_قاموس": "pyopenms.addons.ximparquetfile.get_analyte_dict",
    "بيوبينمس_ادونس_كسيمباركويتفيل_جلب_بيانات_قاموس": "pyopenms.addons.ximparquetfile.get_data_dict",
    "بيوبينمس_ادونس_كسيمباركويتفيل_جلب_شغّل_دف": "pyopenms.addons.ximparquetfile.get_run_df",
    "بيوبينمس_ادونس_كسيمباركويتفيل_جلب_شغّل_قاموس": "pyopenms.addons.ximparquetfile.get_run_dict",
    "بيوبينمس_ادونس_كسيمباركويتفيل_دف_كولومنس": "pyopenms.addons.ximparquetfile.df_columns",
    "بيوبينمس_ادونس_كسيمباركويتفيل_كويري_موبيلوجرامس": "pyopenms.addons.ximparquetfile.query_mobilograms",
    "بيوبينمس_ادونس_كونسينسوسماب_إلى_ارو": "pyopenms.addons.consensusmap.to_arrow",
    "بيوبينمس_ادونس_كونسينسوسماب_إلى_دف": "pyopenms.addons.consensusmap.to_df",
    "بيوبينمس_ادونس_كونسينسوسماب_إلى_فيتور_ارو": "pyopenms.addons.consensusmap.to_feature_arrow",
    "بيوبينمس_ادونس_كونسينسوسماب_إلى_فيتور_باركويت": "pyopenms.addons.consensusmap.to_feature_parquet",
    "بيوبينمس_ادونس_كونسينسوسماب_إلى_فيتور_دف": "pyopenms.addons.consensusmap.to_feature_df",
    "بيوبينمس_ادونس_كونسينسوسماب_إلى_فيتور_قبكس": "pyopenms.addons.consensusmap.to_feature_qpx",
    "بيوبينمس_ادونس_كونسينسوسماب_جلب_دف": "pyopenms.addons.consensusmap.get_df",
    "بيوبينمس_ادونس_كونسينسوسماب_جلب_دف_كولومنس": "pyopenms.addons.consensusmap.get_df_columns",
    "بيوبينمس_ادونس_كونسينسوسماب_جلب_ميتاداتا_دف": "pyopenms.addons.consensusmap.get_metadata_df",
    "بيوبينمس_ادونس_كونسينسوسماب_جلب_ينتينسيتي_دف": "pyopenms.addons.consensusmap.get_intensity_df",
    "بيوبينمس_ادونس_كونسينسوسماب_دف_كولومنس": "pyopenms.addons.consensusmap.df_columns",
    "بيوبينمس_ادونس_كونسينسوسماب_فيتور_كولومنس": "pyopenms.addons.consensusmap.feature_columns",
    "بيوبينمس_ادونس_ماث_كلاس_ماث": "pyopenms.addons.math_class.Math",
    "بيوبينمس_ادونس_ماث_كلاس_ماث_بم_إلى_ماس": "pyopenms.addons.math_class.Math.ppmToMass",
    "بيوبينمس_ادونس_ماث_كلاس_ماث_بم_إلى_ماس_ابس": "pyopenms.addons.math_class.Math.ppmToMassAbs",
    "بيوبينمس_ادونس_ماث_كلاس_ماث_جلب_PPM": "pyopenms.addons.math_class.Math.getPPM",
    "بيوبينمس_ادونس_ماث_كلاس_ماث_جلب_PPM_ابس": "pyopenms.addons.math_class.Math.getPPMAbs",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_إلى_ارو": "pyopenms.addons.mrmtransitiongroupcp.to_arrow",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_إلى_تشروماتوجرام_دف": "pyopenms.addons.mrmtransitiongroupcp.to_chromatogram_df",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_إلى_فيتور_دف": "pyopenms.addons.mrmtransitiongroupcp.to_feature_df",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_تشروماتوجرام_دف_كولومنس": "pyopenms.addons.mrmtransitiongroupcp.chromatogram_df_columns",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_جلب_تشروماتوجرام_دف": "pyopenms.addons.mrmtransitiongroupcp.get_chromatogram_df",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_جلب_تشروماتوجرام_دف_كولومنس": "pyopenms.addons.mrmtransitiongroupcp.get_chromatogram_df_columns",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_جلب_فيتور_دف": "pyopenms.addons.mrmtransitiongroupcp.get_feature_df",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_جلب_فيتور_دف_كولومنس": "pyopenms.addons.mrmtransitiongroupcp.get_feature_df_columns",
    "بيوبينمس_ادونس_مرمترانسيتيونجراوبكب_فيتور_دف_كولومنس": "pyopenms.addons.mrmtransitiongroupcp.feature_df_columns",
    "بيوبينمس_ادونس_مزيدينتملفيل_حمّل": "pyopenms.addons.mzidentmlfile.load",
    "بيوبينمس_ادونس_مزيدينتملفيل_ستور": "pyopenms.addons.mzidentmlfile.store",
    "بيوبينمس_ادونس_مسبيكتروم_إلى_ارو": "pyopenms.addons.msspectrum.to_arrow",
    "بيوبينمس_ادونس_مسبيكتروم_إلى_دف": "pyopenms.addons.msspectrum.to_df",
    "بيوبينمس_ادونس_مسبيكتروم_جلب_أساس_بيك": "pyopenms.addons.msspectrum.get_base_peak",
    "بيوبينمس_ادونس_مسبيكتروم_جلب_بيانات_قاموس": "pyopenms.addons.msspectrum.get_data_dict",
    "بيوبينمس_ادونس_مسبيكتروم_جلب_تيك": "pyopenms.addons.msspectrum.get_tic",
    "بيوبينمس_ادونس_مسبيكتروم_جلب_دف": "pyopenms.addons.msspectrum.get_df",
    "بيوبينمس_ادونس_مسبيكتروم_جلب_دف_كولومنس": "pyopenms.addons.msspectrum.get_df_columns",
    "بيوبينمس_ادونس_مسبيكتروم_دف_كولومنس": "pyopenms.addons.msspectrum.df_columns",
    "بيوبينمس_ادونس_مسبيكتروم_ينتينسيتي_ين_مدى": "pyopenms.addons.msspectrum.intensityInRange",
    "بيوبينمس_ادونس_مستشروماتوجرام_إلى_ارو": "pyopenms.addons.mschromatogram.to_arrow",
    "بيوبينمس_ادونس_مستشروماتوجرام_إلى_دف": "pyopenms.addons.mschromatogram.to_df",
    "بيوبينمس_ادونس_مستشروماتوجرام_جلب_بيانات_قاموس": "pyopenms.addons.mschromatogram.get_data_dict",
    "بيوبينمس_ادونس_مستشروماتوجرام_جلب_دف": "pyopenms.addons.mschromatogram.get_df",
    "بيوبينمس_ادونس_مستشروماتوجرام_جلب_دف_كولومنس": "pyopenms.addons.mschromatogram.get_df_columns",
    "بيوبينمس_ادونس_مستشروماتوجرام_دف_كولومنس": "pyopenms.addons.mschromatogram.df_columns",
    "بيوبينمس_ادونس_مسيكسبيريمينت_إلى_ارو": "pyopenms.addons.msexperiment.to_arrow",
    "بيوبينمس_ادونس_مسيكسبيريمينت_إلى_دف": "pyopenms.addons.msexperiment.to_df",
    "بيوبينمس_ادونس_مسيكسبيريمينت_ارو_كولومنس": "pyopenms.addons.msexperiment.arrow_columns",
    "بيوبينمس_ادونس_مسيكسبيريمينت_جلب_دف": "pyopenms.addons.msexperiment.get_df",
    "بيوبينمس_ادونس_مسيكسبيريمينت_جلب_دف_كولومنس": "pyopenms.addons.msexperiment.get_df_columns",
    "بيوبينمس_ادونس_مسيكسبيريمينت_جلب_ماسقل_دف": "pyopenms.addons.msexperiment.get_massql_df",
    "بيوبينمس_ادونس_مسيكسبيريمينت_جلب_يون_دف": "pyopenms.addons.msexperiment.get_ion_df",
    "بيوبينمس_ادونس_مسيكسبيريمينت_دف_كولومنس": "pyopenms.addons.msexperiment.df_columns",
    "بيوبينمس_ادونس_موبيلوجرام_إلى_ارو": "pyopenms.addons.mobilogram.to_arrow",
    "بيوبينمس_ادونس_موبيلوجرام_إلى_دف": "pyopenms.addons.mobilogram.to_df",
    "بيوبينمس_ادونس_موبيلوجرام_جلب_بيانات_قاموس": "pyopenms.addons.mobilogram.get_data_dict",
    "بيوبينمس_ادونس_موبيلوجرام_جلب_دف": "pyopenms.addons.mobilogram.get_df",
    "بيوبينمس_ادونس_موبيلوجرام_جلب_دف_كولومنس": "pyopenms.addons.mobilogram.get_df_columns",
    "بيوبينمس_ادونس_موبيلوجرام_دف_كولومنس": "pyopenms.addons.mobilogram.df_columns",
    "بيوبينمس_ادونس_نص_دتيب": "pyopenms.addons.string_dtype",
    "بيوبينمس_ادونس_يدكسملفيل_حمّل": "pyopenms.addons.idxmlfile.load",
    "بيوبينمس_ادونس_يدكسملفيل_ستور": "pyopenms.addons.idxmlfile.store",
    "بيوبينمس_ادونس_يناوت_ليستس_ينستال": "pyopenms.addons.inout_lists.install",
    "بيوبينمس_بلوتينج_بلوت_تشروماتوجرام": "pyopenms.plotting.plot_chromatogram",
    "بيوبينمس_بلوتينج_بلوت_سبيكتروم": "pyopenms.plotting.plot_spectrum",
    "بيوبينمس_بلوتينج_ميرور_بلوت_سبيكتروم": "pyopenms.plotting.mirror_plot_spectrum",
}

PYOPENMS_CONSTS = {
    "بيوبينمس_BLACK_MOULD": "pyopenms.BLACK_MOULD",
    "بيوبينمس_BULL_بريس": "pyopenms.BULL_BREESE",
    "بيوبينمس_CCS": "pyopenms.CCS",
    "بيوبينمس_FAIMS_كومبينساتيون_فولتاج": "pyopenms.FAIMS_COMPENSATION_VOLTAGE",
    "بيوبينمس_GUY": "pyopenms.GUY",
    "بيوبينمس_HOPP_WOODS": "pyopenms.HOPP_WOODS",
    "بيوبينمس_KYTE_دوليتل": "pyopenms.KYTE_DOOLITTLE",
    "بيوبينمس_SIZE_OF_بروتيوميكس_PKA_سكاليس": "pyopenms.SIZE_OF_PROTEOMICS_PKA_SCALES",
    "بيوبينمس_SIZE_OF_دريفتيميونيت": "pyopenms.SIZE_OF_DRIFTTIMEUNIT",
    "بيوبينمس_VSSC": "pyopenms.VSSC",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_EMPTY_VALUE": "pyopenms.addons.datavalue_class.DataValue.EMPTY_VALUE",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_INT_LIST": "pyopenms.addons.datavalue_class.DataValue.INT_LIST",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_INT_VALUE": "pyopenms.addons.datavalue_class.DataValue.INT_VALUE",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_داوبل_LIST": "pyopenms.addons.datavalue_class.DataValue.DOUBLE_LIST",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_داوبل_VALUE": "pyopenms.addons.datavalue_class.DataValue.DOUBLE_VALUE",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_نص_LIST": "pyopenms.addons.datavalue_class.DataValue.STRING_LIST",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_قيمة_نص_VALUE": "pyopenms.addons.datavalue_class.DataValue.STRING_VALUE",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_نوع_EMPTY_VALUE": "pyopenms.addons.datavalue_class.DataType.EMPTY_VALUE",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_نوع_INT_LIST": "pyopenms.addons.datavalue_class.DataType.INT_LIST",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_نوع_INT_VALUE": "pyopenms.addons.datavalue_class.DataType.INT_VALUE",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_نوع_داوبل_LIST": "pyopenms.addons.datavalue_class.DataType.DOUBLE_LIST",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_نوع_داوبل_VALUE": "pyopenms.addons.datavalue_class.DataType.DOUBLE_VALUE",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_نوع_نص_LIST": "pyopenms.addons.datavalue_class.DataType.STRING_LIST",
    "بيوبينمس_ادونس_داتافالوي_كلاس_بيانات_نوع_نص_VALUE": "pyopenms.addons.datavalue_class.DataType.STRING_VALUE",
    "بيوبينمس_ادونس_مسبيكتروم_TYPE_تشيكينج": "pyopenms.addons.msspectrum.TYPE_CHECKING",
    "بيوبينمس_ادونس_يناوت_ليستس_LIST": "pyopenms.addons.inout_lists.LIST",
    "بيوبينمس_ادونس_يناوت_ليستس_TUPLE": "pyopenms.addons.inout_lists.TUPLE",
    "بيوبينمس_بجيلقفيست": "pyopenms.BJELLQVIST",
    "بيوبينمس_سيليرو": "pyopenms.SILLERO",
    "بيوبينمس_كونستانتس_BOHR_راديوس": "pyopenms.Constants.BOHR_RADIUS",
    "بيوبينمس_كونستانتس_CAL_PER_JOULE": "pyopenms.Constants.CAL_PER_JOULE",
    "بيوبينمس_كونستانتس_DEG_PER_RAD": "pyopenms.Constants.DEG_PER_RAD",
    "بيوبينمس_كونستانتس_E": "pyopenms.Constants.E",
    "بيوبينمس_كونستانتس_F": "pyopenms.Constants.F",
    "بيوبينمس_كونستانتس_FINE_ستروكتور_كونستانت": "pyopenms.Constants.FINE_STRUCTURE_CONSTANT",
    "بيوبينمس_كونستانتس_GAS_كونستانت": "pyopenms.Constants.GAS_CONSTANT",
    "بيوبينمس_كونستانتس_JOULE_PER_CAL": "pyopenms.Constants.JOULE_PER_CAL",
    "بيوبينمس_كونستانتس_MM_PER_INCH": "pyopenms.Constants.MM_PER_INCH",
    "بيوبينمس_كونستانتس_MOL": "pyopenms.Constants.MOL",
    "بيوبينمس_كونستانتس_M_PER_FOOT": "pyopenms.Constants.M_PER_FOOT",
    "بيوبينمس_كونستانتس_NA": "pyopenms.Constants.NA",
    "بيوبينمس_كونستانتس_PI": "pyopenms.Constants.PI",
    "بيوبينمس_كونستانتس_R": "pyopenms.Constants.R",
    "بيوبينمس_كونستانتس_RAD_PER_DEG": "pyopenms.Constants.RAD_PER_DEG",
    "بيوبينمس_كونستانتس_SPEED_OF_LIGHT": "pyopenms.Constants.SPEED_OF_LIGHT",
    "بيوبينمس_كونستانتس_افوجادرو": "pyopenms.Constants.AVOGADRO",
    "بيوبينمس_كونستانتس_بروتون_MASS": "pyopenms.Constants.PROTON_MASS",
    "بيوبينمس_كونستانتس_بروتون_MASS_U": "pyopenms.Constants.PROTON_MASS_U",
    "بيوبينمس_كونستانتس_بريكورسور_ERROR_PPM_وسيربارام": "pyopenms.Constants.PRECURSOR_ERROR_PPM_USERPARAM",
    "بيوبينمس_كونستانتس_بلانك": "pyopenms.Constants.PLANCK",
    "بيوبينمس_كونستانتس_بولتزمان": "pyopenms.Constants.BOLTZMANN",
    "بيوبينمس_كونستانتس_جرافيتاتيونال_كونستانت": "pyopenms.Constants.GRAVITATIONAL_CONSTANT",
    "بيوبينمس_كونستانتس_فارادي": "pyopenms.Constants.FARADAY",
    "بيوبينمس_كونستانتس_فاكوم_بيرميبيليتي": "pyopenms.Constants.VACUUM_PERMEABILITY",
    "بيوبينمس_كونستانتس_فاكوم_بيرميتيفيتي": "pyopenms.Constants.VACUUM_PERMITTIVITY",
    "بيوبينمس_كونستانتس_فراجمينت_انوتاتيون_وسيربارام": "pyopenms.Constants.FRAGMENT_ANNOTATION_USERPARAM",
    "بيوبينمس_كونستانتس_ك13ك12_ماسديف_U": "pyopenms.Constants.C13C12_MASSDIFF_U",
    "بيوبينمس_كونستانتس_نيوترون_MASS": "pyopenms.Constants.NEUTRON_MASS",
    "بيوبينمس_كونستانتس_نيوترون_MASS_U": "pyopenms.Constants.NEUTRON_MASS_U",
    "بيوبينمس_كونستانتس_يبسيلون": "pyopenms.Constants.EPSILON",
    "بيوبينمس_كونستانتس_يليكترون_MASS": "pyopenms.Constants.ELECTRON_MASS",
    "بيوبينمس_كونستانتس_يليكترون_MASS_U": "pyopenms.Constants.ELECTRON_MASS_U",
    "بيوبينمس_كونستانتس_يليمينتاري_تشارج": "pyopenms.Constants.ELEMENTARY_CHARGE",
    "بيوبينمس_ليهنينجير": "pyopenms.LEHNINGER",
    "بيوبينمس_ميليسيكوند": "pyopenms.MILLISECOND",
    "بيوبينمس_يسينبيرج": "pyopenms.EISENBERG",
    "بيوبينمس_يسينبيرج_كونسينسوس": "pyopenms.EISENBERG_CONSENSUS",
    "بيوبينمس_يمبوس": "pyopenms.EMBOSS",
}

IMPORT_MODULES = ['pyopenms', 'pyopenms.Constants', 'pyopenms.addons', 'pyopenms.addons.consensusmap', 'pyopenms.addons.datavalue_class', 'pyopenms.addons.featurefinderalgorithmmetaboident', 'pyopenms.addons.featuremap', 'pyopenms.addons.idxmlfile', 'pyopenms.addons.inout_lists', 'pyopenms.addons.math_class', 'pyopenms.addons.mobilogram', 'pyopenms.addons.mrmtransitiongroupcp', 'pyopenms.addons.mschromatogram', 'pyopenms.addons.msexperiment', 'pyopenms.addons.msspectrum', 'pyopenms.addons.mzidentmlfile', 'pyopenms.addons.peak1d', 'pyopenms.addons.peptideidentificationlist', 'pyopenms.addons.pepxmlfile', 'pyopenms.addons.proforma', 'pyopenms.addons.singletons', 'pyopenms.addons.xicparquetfile', 'pyopenms.addons.ximparquetfile', 'pyopenms.addons.xipmparquetfile', 'pyopenms.plotting']
IMPORT_CHECK = r"(?<![\w.])(?:pyopenms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYOPENMS_HELP = [
    "# pyopenms - مكتبة pyopenms للغة APL",
]

_PYOPENMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyopenms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYOPENMS_CONSTS:
        return PYOPENMS_CONSTS[word]
    if word in PYOPENMS_FUNCS:
        return PYOPENMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYOPENMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYOPENMS_TOKEN.sub(_pyopenms_replace, text)
