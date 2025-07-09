package com.vald3nir.myexams.presentation.components

import androidx.compose.runtime.Composable
import androidx.compose.ui.res.stringResource
import com.vald3nir.myexams.R
import com.vald3nir.myexams.domain.dto.ExamDTO
import com.vald3nir.toolkit.compose.components.base.DefaultSpaceHeight
import com.vald3nir.toolkit.compose.components.base.ToolkitCard
import com.vald3nir.toolkit.compose.components.base.ToolkitRow
import com.vald3nir.toolkit.compose.components.base.ToolkitText
import com.vald3nir.toolkit.compose.designSystem.schema.ScreenColorSchema

@Composable
internal fun ComponentExamDate(colors: ScreenColorSchema, exam: ExamDTO, onClick: () -> Unit = {}) {
    DefaultSpaceHeight()
    ToolkitCard(backgroundColor = colors.itemListBackgroundColor, onClick = onClick) {
        ToolkitRow {
            ToolkitText.Label(
                text = stringResource(R.string.exam_date_),
                textColor = colors.itemListTextColor
            )
            ToolkitText.Label(
                text = exam.date.orEmpty(),
                textColor = colors.itemListTextColor
            )
        }
    }
}