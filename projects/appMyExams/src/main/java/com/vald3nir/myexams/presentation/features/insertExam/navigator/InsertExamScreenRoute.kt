package com.vald3nir.myexams.presentation.features.insertExam.navigator

import com.vald3nir.toolkit.helpers.navigation.UiDestination
import kotlinx.serialization.Serializable

sealed interface InsertExamScreenRoute : UiDestination {
    @Serializable
    data object SelectLab : InsertExamScreenRoute

    @Serializable
    data object SelectDate : InsertExamScreenRoute

    @Serializable
    data object InsertExam : InsertExamScreenRoute
}