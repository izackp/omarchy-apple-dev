//
//  CDLocalImage+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "CDLocalImage+CoreDataProperties.h"

@implementation CDLocalImage (CoreDataProperties)

+ (NSFetchRequest<CDLocalImage *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"LocalImage"];
}

@dynamic filePath;
@dynamic fileSize;
@dynamic isDirty;
@dynamic lastUploadError;
@dynamic markedForDeletion;
@dynamic modifiedAt;
@dynamic moved;
@dynamic needsUpload;
@dynamic onlineUrl;
@dynamic thumbnail;
@dynamic uploadTries;
@dynamic subject;

@end
