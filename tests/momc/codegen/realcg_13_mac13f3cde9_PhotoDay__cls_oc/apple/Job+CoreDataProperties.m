//
//  Job+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Job+CoreDataProperties.h"

@implementation Job (CoreDataProperties)

+ (NSFetchRequest<Job *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Job"];
}

@dynamic accessCode;
@dynamic accessMode;
@dynamic apRequiresSubjectDetails;
@dynamic date;
@dynamic expiresAt;
@dynamic giftCardSheetId;
@dynamic hasSeenAdvancePayInfoModal;
@dynamic hasSeenOptInModal;
@dynamic hasSeenStorePreviewModal;
@dynamic hasTags;
@dynamic identifier;
@dynamic logoUrl;
@dynamic metaContactPhone;
@dynamic metaLabId;
@dynamic metaLabName;
@dynamic metaStudioEmail;
@dynamic metaStudioId;
@dynamic metaStudioLogo;
@dynamic metaStudioName;
@dynamic name;
@dynamic openedAt;
@dynamic pathId;
@dynamic previewStore;
@dynamic priceSheetId;
@dynamic searchOptAllPhotos;
@dynamic searchOptFaceFind;
@dynamic searchOptTags;
@dynamic status;
@dynamic studioId;
@dynamic studioName;
@dynamic type;
@dynamic apOffer;
@dynamic labThemeProperties;
@dynamic offer;
@dynamic ownerList;
@dynamic photos;
@dynamic subjectList;

@end
