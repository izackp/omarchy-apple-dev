//
//  GalleryItem+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "GalleryItem+CoreDataProperties.h"

@implementation GalleryItem (CoreDataProperties)

+ (NSFetchRequest<GalleryItem *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"GalleryItem"];
}

@dynamic faceCount;
@dynamic forbidDownload;
@dynamic height;
@dynamic identifier;
@dynamic imageUrl;
@dynamic imgName;
@dynamic width;
@dynamic orderItemProductX;

@end
